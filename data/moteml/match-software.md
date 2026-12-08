# moteml/match-software

## Resumen

MoteML match-software 0.8.0 es un componente de resolución de entidades para inventarios de software, desarrollado por MoteML (proyecto asociado a vigilguard.com). No es un modelo neuronal: es un método determinista empaquetado como librería que agrupa los distintos nombres con los que aparece un mismo programa instalado en un parque de equipos. Resuelve un problema concreto de gestión de activos TI: en exportaciones de SCCM, Intune, Lansweeper o scripts de PowerShell, un mismo producto aparece decenas de veces bajo variantes de versión, arquitectura, idioma y ámbito de instalación, lo que oculta el número real de copias desplegadas.

La decisión de no publicar pesos es deliberada. Según la model card, MoteML midió primero qué aportaba la coincidencia difusa existente y concluyó que una limpieza de nombres más un emparejamiento difuso estricto ya agrupaba bien sobre nombres de fabricantes no vistos durante el diseño, y que los fallos restantes requieren conocimiento específico de cada producto, algo que un modelo pequeño entrenado con nombres no tendría. Por eso el repositorio contiene únicamente la configuración del método (`settings.json`) y la model card.

El método combina normalización de cadenas con `rapidfuzz` WRatio (umbral 0,94) y logra un F1 de agrupación del 92,2% sobre un inventario de prueba de 2.431 nombres y 513 productos de fabricantes no vistos. Está pensado para ejecutarse en CPU, sin GPU ni dependencias de inferencia neuronal, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No neuronal; pipeline determinista de normalizacion de cadenas + emparejamiento difuso (rapidfuzz WRatio) |
| Parametros totales | 0 (no se publican pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (procesa nombres de programa individuales y listas de inventario) |
| Tipos de cuantizacion | No aplica (sin pesos) |
| Idiomas soportados | Ingles (etiqueta `en`); los nombres de producto procesados pueden contener otros idiomas, pero el metodo esta disenado sobre convenciones de nomenclatura en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio contiene `settings.json` y la model card, sin pesos) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento en el sentido habitual. El componente implementa un pipeline de dos pasos: primero limpia ambos nombres eliminando versiones, hashes de build, tipo de procesador, idioma, ámbito de instalación ("Installed for Current User", "Machine-Wide Installer"), canal de release (Beta, Preview, ESR, EAP) y palabras como "setup" o "for Windows", conservando las palabras de edición ("Pro", "Free", "Lite") porque marcan una licencia distinta; después declara que dos nombres corresponden al mismo producto si las cadenas limpias son iguales o alcanzan una similitud de 0,94 o superior en `rapidfuzz` WRatio.

El umbral y la elección de la métrica se seleccionaron sobre fabricantes de desarrollo evaluando cómo agrupaban inventarios completos, no pares aislados. La configuración resultante se publica en `settings.json`. La model card justifica explícitamente la ausencia de pesos: sobre nombres del repositorio de paquetes de Windows (winget-pkgs, MIT) de fabricantes nunca usados durante el diseño, la limpieza más el emparejamiento estricto ya funcionaba bien, y los fallos restantes exigirían conocimiento por producto que un modelo pequeño entrenado con nombres no posee.

## Capacidades

- Agrupación de nombres de software instalado en grupos de producto, con separación de producto, versión y tipo de procesador.
- Emparejamiento por pares de nombres (`moteml.match_software`) con salida estructurada que indica si son el mismo producto.
- Análisis de un nombre individual (`moteml.parse_software`) para extraer producto, versión y arquitectura.
- Agrupación de listas completas (`moteml.group_software`) y procesamiento de ficheros CSV o XLSX con una columna de nombres de visualización.
- Integración como caso de uso predefinido (`moteml run software-inventory`) que produce una línea por producto.
- Ejecución en CPU, sin GPU ni requisitos de memoria de modelo.
- Capacidad de distinguir productos del mismo fabricante con nombres próximos (JDK frente a JRE, TreeSize frente a TreeSize Free): retiene el 96,6% de pares distintos.
- Capacidad de unir variantes que solo difieren en versión: acierta en el 99,8% de esos pares.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto; no es un modelo de lenguaje.

## Casos de uso

- Consolidación de inventarios de software en gestión de activos TI: dado un export de SCCM, Intune o Lansweeper, el componente agrupa las decenas de variantes de cada producto y permite contar copias reales por producto en lugar de por cadena de nombre.
- Racionalización de licencias: al agrupar instalaciones por producto y versión, se puede comparar el número de asientos desplegados con las licencias contratadas y detectar exceso o infrautilización.
- Detección de software no autorizado: tras agrupar, un catálogo de productos permitidos se compara contra los grupos resultantes y aflora software fuera de política que de otro modo quedaría oculto entre variantes de nombre.
- Normalización previa a la carga en un CMDB: el paso de agrupación se ejecuta antes de ingerir los datos en el sistema de gestión de configuración, de modo que el CMDB recibe identificadores de producto estables en lugar de cadenas libres.
- Análisis de parque para migraciones: agrupar por producto y versión permite dimensionar cuántos equipos quedan en una versión antigua (por ejemplo, una rama ESR concreta de un navegador) antes de planificar la actualización.
- Preprocesamiento en pipelines de datos de seguridad: la agrupación de nombres de software instalado alimenta inventarios usados en evaluación de vulnerabilidades, donde la coincidencia por producto y versión es requisito para cruzar con bases de CVE.
- Limpieza de datos en integraciones entre herramientas: al normalizar nombres de proveedores distintos antes de fusionar inventarios de dos organizaciones, se evitan duplicados sistemáticos en el resultado.

## Benchmarks y rendimiento

Datos publicados en la model card sobre un inventario de prueba de 2.431 nombres correspondientes a 513 productos de fabricantes no vistos durante el diseño:

| Metodo | F1 de agrupacion |
|---|---|
| moteml match-software | 92,2% |
| match-company (disenado para nombres de empresa) | 55,9% |
| Emparejamiento difuso simple sobre nombres en bruto (rapidfuzz WRatio) | 50,3% |

Métricas adicionales reportadas por el autor:

| Metrica | Valor |
|---|---|
| Pares del mismo fabricante con productos distintos correctamente separados | 96,6% |
| Pares que solo difieren en version correctamente unidos | 99,8% |
| F1 sobre fabricantes de desarrollo | 97,5% |

El conjunto de prueba, los inventarios de ejemplo y el script que recalcula estas cifras están publicados en el dataset `moteml/match-software-bench`.

## Requisitos de hardware

- Inferencia en CPU exclusivamente; no requiere GPU ni VRAM.
- Memoria principal: no se especifica un mínimo en la información disponible; el procesamiento es sobre listas de cadenas y depende del tamaño del inventario, no de un modelo.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo de consumo; no hay requisito de hardware gráfico.
- Despliegue: paquete Python instalable con `pip install "moteml[match]"`, con interfaz de línea de comandos (`moteml match software`) y API Python. No aplican vLLM, llama.cpp, Ollama ni TGI porque no hay pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Componente | Enfoque | Pesos | F1 de agrupacion (inventario de prueba) | Licencia |
|---|---|---|---|---|
| moteml match-software 0.8.0 | Limpieza + rapidfuzz WRatio, umbral 0,94 | No | 92,2% | Apache 2.0 |
| match-company | Disenado para nombres de empresa | No disponible | 55,9% | No disponible |
| rapidfuzz WRatio sobre nombres en bruto | Coincidencia difusa sin limpieza | No | 50,3% | MIT (rapidfuzz) |

No se dispone de comparación con otros componentes de resolución de entidades de software en la información proporcionada.

## Limitaciones y advertencias

- No detecta productos renombrados ("RealVNC Viewer" frente a "VNC Viewer") ni productos instalados bajo el nombre de otro idioma ("TurtleEditor" frente a "海龟编辑器"); esos casos requieren conocimiento por producto que el método no incorpora.
- No puede separar productos que Windows muestra bajo un mismo nombre: Adobe Acrobat Pro y Reader aparecen ambos como "Adobe Acrobat (64-bit)".
- El F1 cae del 97,5% en fabricantes de desarrollo al 92,2% en fabricantes no vistos, lo que indica que la limpieza está parcialmente ajustada a las convenciones de nomenclatura con las que se diseñó.
- El umbral de 0,94 sobre rapidfuzz WRatio es un compromiso fijo; inventarios con convenciones muy distintas pueden requerir revisión del umbral.
- El método está pensado para nombres en inglés; la cobertura de convenciones de nomenclatura en otros idiomas no está documentada.
- Riesgo de falsos positivos en nombres muy próximos de productos distintos que no estén cubiertos por las reglas de edición ("Pro", "Free", "Lite").
- No es un modelo de lenguaje: no genera texto, no razona y no admite tool calling ni uso agéntico.
- Licencia Apache 2.0 permite uso comercial; conviene verificar las dependencias (rapidfuzz, MIT) en la distribución final.
- El repositorio no contiene pesos; quien espere un modelo entrenado para fine-tuning no encontrará artefactos utilizables en ese sentido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moteml/match-software
- Dataset de benchmark: https://huggingface.co/datasets/moteml/match-software-bench
- Organización MoteML en Hugging Face: https://huggingface.co/moteml
- Repositorio de paquetes de Windows usado para los nombres de prueba: winget-pkgs (MIT), referenciado en la model card
- rapidfuzz (dependencia de emparejamiento, MIT, Max Bachmann): https://github.com/rapidfuzz/RapidFuzz
- Contacto del autor: support@vigilguard.com
