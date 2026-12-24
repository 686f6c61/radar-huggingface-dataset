# moteml/match-company

## Resumen

MoteML match-company es un componente de resolución de entidades (entity matching) para nombres de empresas, publicado por moteml y distribuido a través de Hugging Face. No contiene pesos entrenados: es un paquete de software con una heurística determinista cuyo objetivo es identificar y agrupar las distintas grafías del mismo proveedor en listas como un vendor master, una exportación de cuentas por pagar (AP) o un listado de editores de software ("IBM Corp.", "I.B.M. Corporation" e "International Business Machines Corp" se consideran la misma empresa).

Su relevancia radica en que, según la medición del propio autor sobre 600 pares difíciles de nombres de proveedores del gobierno federal de EE. UU., el método alcanza un 83,7 % de acierto, por encima de un modelo de lenguaje de 27.000 millones de parámetros (83,2 %), de rapidfuzz WRatio sobre nombres limpios (77,8 %) y de embeddings all-MiniLM-L6-v2 (72,8 %). La conclusión del autor es que un modelo entrenado no aportaba nada que el método gratuito no resolviera ya.

El repositorio solo aloja la configuración del método (`settings.json`) y la model card, y la herramienta se instala como extra de Python (`pip install "moteml[match]"`) con los comandos `moteml match company` y la API `moteml.match_company` / `moteml.group_companies`. Funciona en CPU, sin GPU ni inferencia de red neuronal, y está orientado a nombres de empresa en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heurística determinista de comparación de cadenas (sin red neuronal): limpieza de nombres + similitud rapidfuzz WRatio + regla de siglas + agrupación por nombre líder |
| Parametros totales | 0 (no contiene pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica (sin pesos) |
| Idiomas soportados | Inglés (nombres de empresa con formato anglosajón; no probado en otros alfabetos) |
| Licencia | Apache 2.0 |
| Formato de pesos | No se distribuyen pesos (solo `settings.json`); librería `moteml`, instalación vía `pip install "moteml[match]"` |

## Arquitectura y entrenamiento

No existe entrenamiento ni fase de ajuste (RLHF, DPO ni supervisado). El componente aplica una cadena de reglas documentada por el autor en cinco pasos. Primero limpia ambos nombres: minúsculas, eliminación de puntuación, conversión de "&" en "and", eliminación de sufijos societarios (Inc, LLC, Corp, etc.) y unión de iniciales sueltas ("I.B.M." pasa a "ibm"). Después evalúa la similitud de los nombres limpios con rapidfuzz WRatio (librería MIT de Max Bachmann) con umbral 0,86, con una excepción: si las palabras distintivas difieren una vez apartadas las palabras comunes y de sector (Security, Labs, AI, Networks, etc.), los nombres no se fusionan ("Bright Security" y "Rig Security" son dos empresas).

Como casos alternativos, funde dos nombres si uno es el conjunto de iniciales del otro, incluso tras cierta palabra compartida o de país ("UK AISI", "AISI" y "UK AI Security Institute" son la misma). Para agrupar listas largas utiliza un nombre líder por grupo (evitando cadenas de coincidencias aproximadas que propaguen errores), considera como comunes las palabras que aparecen en muchos nombres de esa lista concreta ("Engineering" entre contratistas) y descarta que un nombre entre en un grupo cuyos miembros sean demasiado distintos entre sí. La etiqueta del grupo se elige por preferencia: grafía más completa cuando las palabras extra solo describen el sector ("Palo Alto Networks"), nombre matriz sobre sus unidades ("Cisco" sobre "Cisco Talos"), nombre desarrollado sobre siglas o, en último término, la grafía más frecuente.

Todo el material de validación, incluidos los pares de test y el script de recálculo, se publica en el dataset `moteml/match-company-bench`.

## Capacidades

- Emparejamiento por pares de nombres de empresa mediante `moteml.match_company`, con salida booleana, puntuación (`score`) y justificación (`why`).
- Agrupación por lotes de listas de nombres mediante `moteml.group_companies`, devolviendo identificadores de grupo.
- Procesado por línea de comandos con `moteml match company vendors.csv --column vendor_name --out grouped.csv` y modo de comparación puntual con `--pair`.
- Limpieza normalizada de nombres: sufijos societarios, puntuación, ampersand y siglas escritas con puntos.
- Regla de siglas y acrónimos compartidos o con prefijos de país o empresa matriz.
- Lógica de agrupación que evita el encadenamiento por coincidencias aproximadas.
- Ejecución íntegra en CPU, sin GPU, sin descarga de pesos y sin llamadas a red para la inferencia.
- Heurística de elección de nombre canónico por grupo.
- No incluye capacidades de generación de texto, razonamiento, visión, matemáticas, tool calling ni agentes.

## Casos de uso

- Limpieza de un vendor master en empresas: `moteml group_companies` asigna un número de grupo a cada grafía de proveedor ("Staples Inc", "STAPLES, INC.") para que los registros duplicados se revisen y fusionen antes de consolidar datos maestros.
- Conciliación de cuentas por pagar: detectar proveedores duplicados que reparten el gasto entre varias fichas y provocan totales ocultos y pagos dobles; la salida `grouped.csv` se integra en el flujo de revisión de tesorería.
- Depuración de catálogos de editores de software: identificar que "IBM Corp.", "I.B.M. Corporation" e "International Business Machines Corp" son el mismo editor para consolidar licencias y negociación de contratos.
- Auditoría de gasto público o subvenciones: el método se calibró sobre nombres de proveedores del gobierno federal de EE. UU., lo que lo hace aplicable a conjuntos de beneficiarios con las mismas convenciones de nomenclatura.
- Integración en pipelines de datos como paso previo al matching con identificadores fiscales o direcciones, que el componente todavía no usa.
- Clasificación de proveedores en ERP/CRM: usar el grupo y el nombre canónico propuesto para normalizar etiquetas de proveedor en informes de compras.
- Revisión manual asistida: la API devuelve el campo `why` con la razón del emparejamiento, útil para priorizar las decisiones de un revisor humano en colas de duplicados.

## Benchmarks y rendimiento

Actualización: el autor advierte de que el método y su umbral se eligieron mirando los nombres federales del test, por lo que su resultado es una comprobación y no una prueba limpia.

| Método (mismos 600 pares de test) | Acierto |
|---|---|
| moteml match company | 83,7 % |
| qwen3.8:27b (modelo de lenguaje de 27 000 M de parámetros) | 83,2 % |
| rapidfuzz WRatio sobre nombres limpios | 77,8 % |
| embeddings all-MiniLM-L6-v2 | 72,8 % |

Agrupación de una lista real de 64 356 nombres de proveedores federales:

| Métrica | Valor (0.16.1) | Valor (0.16.0) |
|---|---|---|
| Precisión por pares (pares de distinta grafía agrupados que son el mismo proveedor) | 19,5 % | 10,7 % |
| Recall (pares del mismo proveedor encontrados) | 30,3 % | 30,7 % |

El autor indica que ambas cifras subestiman el rendimiento real: los nombres comerciales y los cambios de razón social se cuentan como fallos, y las sucursales con identificador federal propio se cuentan como errores. También señala que la lista contiene muchos proveedores distintos con nombres casi idénticos.

## Requisitos de hardware

- VRAM: 0 GB. El componente no contiene pesos ni ejecuta operaciones en GPU.
- GPU recomendadas: ninguna. Se ejecuta en CPU; no se especifican requisitos de memoria ni de CPU en la documentación disponible.
- Compatibilidad con GPU de consumo: irrelevante, no necesita GPU. Cualquier portátil u ordenador de sobremesa con Python puede ejecutarlo.
- Opciones de despliegue: librería de Python `moteml` (`pip install "moteml[match]"`) y su CLI `moteml match company`. Depende de rapidfuzz (MIT). No aplica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al no existir pesos.
- Latencia y throughput: no disponibles en la información proporcionada. Los únicos tiempos implícitos son los de procesar 64 356 nombres en una lista, sin cifra publicada.

## Comparativa con modelos similares

| Criterio | moteml match company | qwen3.8:27b | rapidfuzz WRatio (nombres limpios) | all-MiniLM-L6-v2 (embeddings) |
|---|---|---|---|---|
| Tipo | Heurística de cadenas | LLM de 27 000 M | Librería de similitud de cadenas | Modelo de embeddings |
| Pesos | No | Sí | No | Sí |
| Licencia | Apache 2.0 | No disponible en la información | MIT | No disponible en la información |
| Acierto en los 600 pares | 83,7 % | 83,2 % | 77,8 % | 72,8 % |
| Hardware | CPU | GPU (no disponible la VRAM exacta) | CPU | CPU o GPU |
| Idiomas | Inglés | Multilingüe (no detallado) | Independiente del idioma | Multilingüe |
| Coste por par | Nulo | Inferencia de un LLM de 27 000 M | Nulo | Inferencia de embeddings |

La información proporcionada no incluye detalles de los modelos comparables más allá de su nombre y resultado en el benchmark.

## Limitaciones y advertencias

- Los nombres comerciales y los cambios de razón social son invisibles para las palabras: "FedEx" frente a "Federal Express Corporation", "Harris Corp" frente a "L3Harris". El autor recomienda mantener una lista de alias para los proveedores críticos.
- Los nombres que comparten solo parte de sus palabras se detectan aproximadamente 6 de cada 10 veces.
- Aproximadamente 1 de cada 11 pares de empresas distintas que comparten una palabra distintiva se fusiona. En listas largas estos errores acumulan (precisión por pares del 19,5 %), por lo que los grupos deben tratarse como candidatos a revisión y no como fusiones automáticas.
- La relación matriz-unidad ("Google", "Google Cloud", "Google DeepMind") solo se resuelve a veces, según los nombres presentes en la lista.
- Los nombres que exigen conocimiento externo no se detectan ("Unit 42" pertenece a Palo Alto Networks).
- Un producto que comparte nombre con la empresa se fusiona con ella ("Wiz Code" se une a "Wiz").
- Los números largos en los nombres pueden separar un mismo proveedor ("JOHNSON CONTROLS #1234" y "#5678"); conviene eliminar antes los números de sucursal o tienda.
- Solo se usan nombres: direcciones e identificadores fiscales, que resolverían muchos casos, no están soportados todavía.
- Diseñado y probado únicamente para nomenclatura corporativa anglosajona; no hay pruebas en otros alfabetos ni idiomas.
- Riesgo de alucinación: no aplica en el sentido generativo (no genera texto libre), pero el campo `why` describe la regla aplicada y no debe interpretarse como una verificación externa.
- Sesgos geográficos: las reglas de prefijos de país y la calibración sobre proveedores federales de EE. UU. no se han validado en otros países.
- Licencia Apache 2.0, que permite uso comercial con atribución y sin royalties; el autor pide contacto en support@vigilguard.com para cuestiones de soporte.
- El modelo está en versiones tempranas (0.16.1), con cambios notables de comportamiento entre 0.16.0 y 0.16.1 (la precisión pasó del 10,7 % al 19,5 % en la lista de 64 356 nombres), lo que implica riesgos de regresión al actualizar.

## Enlaces

- Repositorio Hugging Face: [moteml/match-company](https://huggingface.co/moteml/match-company)
- Dataset de evaluación: [moteml/match-company-bench](https://huggingface.co/datasets/moteml/match-company-bench)
- Organización MoteML: [https://huggingface.co/moteml](https://huggingface.co/moteml)
- Librería dependiente rapidfuzz: [https://github.com/rapidfuzz/RapidFuzz](https://github.com/rapidfuzz/RapidFuzz)
- Contacto declarado: support@vigilguard.com
