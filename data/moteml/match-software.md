# moteml/match-software

## Resumen

`moteml/match-software` es un componente de la librería MoteML (desarrollada por moteml) que agrupa los nombres de un mismo programa instalado en un inventario de software. Resuelve un problema concreto de gestión de activos TI: en exportaciones de SCCM, Intune, Lansweeper o scripts de PowerShell, un mismo producto aparece bajo decenas de variantes por versión, procesador, idioma y ámbito de instalación, lo que distorsiona el recuento real de licencias.

El repositorio no contiene pesos: es un método determinista basado en limpieza de nombres y coincidencia difusa estricta (rapidfuzz WRatio con umbral 0.94) empaquetado con su configuración (`settings.json`). El autor justifica explícitamente esta decisión: antes de construir midió que las coincidencias fallidas requieren conocimiento de cada producto, algo que un modelo pequeño entrenado con nombres no tendría. Es relevante porque ofrece una alternativa ligera, ejecutable en CPU y sin dependencias de GPU para un paso de normalización que suele resolverse con tablas manuales o modelos de propósito general poco adecuados.

Funciona en inglés y en CPU, con licencia Apache 2.0, y se publica como librería `moteml` con interfaz tanto de línea de comandos como de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Metodo determinista basado en reglas y coincidencia difusa (rapidfuzz WRatio) |
| Parametros totales | No disponible (no es un modelo entrenado; no contiene pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (procesamiento de nombres, no de texto largo) |
| Tipos de cuantizacion | No aplica (sin pesos) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio solo contiene `settings.json` y la model card) |

## Arquitectura y entrenamiento

No hay entrenamiento ni red neuronal implicada. El método opera en dos pasos: primero elimina de ambos nombres las variaciones irrelevantes (versiones, hashes de build, tipo de procesador, idioma, ámbito de instalación como "Installed for Current User", canal de release como Beta, Preview, ESR o EAP, y palabras como "setup" o "for Windows"), conservando las palabras de edición ("Pro", "Free", "Lite") que implican licencias distintas. Después decide si dos nombres son el mismo producto cuando los nombres limpios coinciden o alcanzan un 0.94 o más en rapidfuzz WRatio (MIT, por Max Bachmann).

El umbral y la configuración se seleccionaron sobre proveedores de desarrollo midiendo cómo agrupaban inventarios completos. El autor reconoce que parte de la limpieza está ajustada a los hábitos de nomenclatura observados, de ahí la caída de rendimiento entre proveedores de desarrollo y proveedores no vistos. Como componente aguas abajo del ecosistema MoteML, esta pieza encaja en el paso de "match" de un pipeline de datos junto a otros componentes para lectura y etiquetado.

## Capacidades

- Agrupación de nombres de software instalado: asigna a cada nombre un grupo de producto y lo descompone en producto, versión y tipo de procesador (`parse_software`).
- Deduplicación entre pares (`match_software`) y agrupación sobre listas completas (`group_software`), con resultado binario (`{'same': True, ...}`).
- Extracción de producto, versión y arquitectura desde cadenas con formato variado, por ejemplo "Azul Zulu JRE 21.48.17 (21.0.10), 64-bit".
- Ejecución en un flujo de inventario completo mediante CLI (`moteml run software-inventory installed.xlsx --out products.csv`), con una línea por producto.
- Procesamiento en CPU, sin GPU ni descarga de pesos.
- Integración programática en Python (`import moteml`) y en línea de comandos con `pip install "moteml[match]"`.
- No ofrece generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, modo thinking ni capacidades multilingües.

## Casos de uso

- Recuento real de instalaciones de un producto: a partir de un export de SCCM o Intune, `group_software` colapsa las variantes (x64, x86, ES, ro, versión) en un único producto, lo que permite conocer cuántas copias hay de verdad y ajustar licencias.
- Depurar inventarios de Lansweeper o de scripts de PowerShell: normalizar `DisplayName` con `--column DisplayName` produce un CSV consolidado que se puede cruzar con contratos o catálogos de software.
- Conciliación entre inventarios de distintos orígenes: dos herramientas pueden listar el mismo programa con gramática distinta; la coincidencia difusa tras limpiar nombres permite alinear las listas antes de compararlas.
- Detección de duplicados puntuales en revisiones manuales: `moteml match software --pair "..." "..."` responde si dos nombres corresponden al mismo producto, útil en revisiones de una lista concreta.
- Enriquecimiento de un inventario con datos de versión y arquitectura: `parse_software` separa producto, versión y arch en columnas explotables para informes de obsolescencia o auditorías de seguridad.
- Normalización previa a procesos de aprobación de software no autorizado: agrupar por producto antes de aplicar políticas evita falsos positivos cuando la misma aplicación aparece con nombres distintos.

## Benchmarks y rendimiento

El autor publica resultados sobre un inventario de prueba con 2.431 nombres de 513 productos de proveedores no vistos.

| Metodo | F1 de agrupacion |
|---|---|
| moteml match software | 92,2 % |
| match-company (disenado para nombres de empresas) | 55,0 % |
| Coincidencia difusa directa sobre nombres sin limpiar (rapidfuzz WRatio) | 50,3 % |

Además, el método mantiene separados el 96,6 % de productos distintos del mismo proveedor (JDK frente a JRE, TreeSize frente a TreeSize Free) y une el 99,8 % de pares que solo difieren en la versión. En los proveedores de desarrollo alcanzó un 97,5 %, cifra que baja al 92,2 % en proveedores no vistos.

## Requisitos de hardware

- No requiere GPU: el método se ejecuta en CPU y no descarga pesos.
- VRAM estimada: no disponible; no gravita memoria de vídeo.
- GPUs recomendadas: no aplica. Cualquier máquina con CPU moderna es suficiente para el volumen de inventarios de un dispositivo o de un parque pequeño.
- Incluye una dependencia de rapidfuzz (MIT), con implementación en C que escala bien con el número de nombres.
- Opciones de despliegue: instalación local vía `pip install "moteml[match]"`, uso como librería Python o como comando CLI; no se mencionan servidores de inferencia como vLLM o TGI porque no hay modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Enfoque | F1 de agrupacion | Licencia |
|---|---|---|---|---|
| moteml match software | Reglas + coincidencia difusa | Limpieza de nombres y umbral WRatio 0.94 | 92,2 % | Apache 2.0 |
| match-company | Componente de MoteML para nombres de empresas | Diseñado para nombres de compañías | 55,0 % | Apache 2.0 |
| rapidfuzz WRatio sin limpieza | Coincidencia difusa genérica | Comparación directa de cadenas | 50,3 % | MIT |

No se dispone de comparación con otros modelos o librerías específicas de normalización de inventarios de software en la información proporcionada.

## Limitaciones y advertencias

- No detecta productos renombrados ("RealVNC Viewer" y "VNC Viewer") ni nombres en otro idioma ("TurtleEditor" y "海龟编辑器"): ello exige conocimiento específico de cada producto, no una regla.
- No distingue productos que Windows muestra con el mismo nombre: Adobe Acrobat Pro y Reader aparecen ambos como "Adobe Acrobat (64-bit)".
- El rendimiento baja de 97,5 % a 92,2 % entre proveedores de desarrollo y proveedores no vistos, lo que indica que la limpieza está parcialmente ajustada a los hábitos de nomenclatura de origen.
- Solo soporta inglés; la limpieza de palabras y prefijos está pensada para nombres en inglés.
- No resuelve semántica ni contexto: dos cadenas que no compartan casi literalmente después de limpiar no se unirán aunque designen el mismo producto.
- Licencia Apache 2.0, sin restricciones particulares para uso comercial según la información disponible.
- Riesgo de falso positivo al cruzar el umbral de 0.94 con nombres parecidos de productos distintos del mismo fabricante; el autor reporta que mantiene separados el 96,6 % de estos casos, no el 100 %.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/moteml/match-software
- Dataset de benchmark del método: https://huggingface.co/datasets/moteml/match-software-bench
- Organización MoteML en Hugging Face: https://huggingface.co/moteml
- Proyecto rapidfuzz: https://github.com/rapidfuzz/RapidFuzz
- Contacto indicado por el autor: support@vigilguard.com
