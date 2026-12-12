# manateelazycat/GLM-5.3-Flash-TensorFold-Runtime

## Resumen

GLM-5.3-Flash-TensorFold-Runtime es un artefacto de inferencia publicado por el usuario manateelazycat en Hugging Face. No se trata de un modelo de lenguaje con pesos entrenados, sino de un runtime de inferencia empaquetado para ARM64 SM110, orientado a dos nodos NVIDIA Thor con driver 595.78. El repositorio, de 18,7 GB, contiene binarios, manifiestos y artefactos de despliegue, y la propia model card indica explícitamente que no incluye pesos de modelo, datos de usuario, cachés de compilador ni superposiciones de test.

La versión documentada es la 0.5.25 y su cambio principal es una corrección del comportamiento del asignador de memoria durante la fase de prefill: solo los segmentos del pool por defecto completamente inactivos en la GPU actual cuentan para el umbral de liberación de 512 MiB, excluyendo pools privados de CUDA Graph retenidos y fragmentos divididos no liberables. Según la model card, los pesos y la precisión numérica no cambian respecto a 0.5.23.

Por tanto, esta ficha describe un componente de infraestructura de despliegue para los modelos GLM 5.3 Flash y DFlash2, no un modelo en sí. Los pesos deben descargarse por separado y bajo sus licencias respectivas, lo que condiciona cualquier evaluación de capacidades, benchmarks o requisitos de cómputo del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (runtime de inferencia para ARM64 SM110; el modelo subyacente no se detalla) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | ventana de petición de 1.048.576 tokens (según model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (pesos DFlash2 no comerciales, según model card) |
| Formato de pesos | no aplica: el repositorio no contiene pesos; incluye binarios, manifiestos y artefactos de runtime |

## Arquitectura y entrenamiento

El artefacto es un runtime de inferencia, no un modelo entrenado, por lo que no procede hablar de datos de entrenamiento ni de RLHF/DPO. La model card describe un entorno de ejecución para ARM64 con arquitectura SM110 sobre dos nodos NVIDIA Thor y driver 595.78, con capacidad declarada de ocho streams concurrentes, una ventana de petición de 1.048.576 tokens y 2.662.400 slots de KV compartidos.

El cambio técnico de la versión 0.5.25 afecta a la gestión de memoria del asignador durante el prefill: se restringe el cómputo del umbral de liberación de 512 MiB a segmentos del pool por defecto completamente inactivos en la GPU actual, excluyendo pools privados de CUDA Graph y fragmentos divididos no liberables. Se mantienen habilitados los módulos Mia 0118, 0116 y 0119, la ventana de verificación de copia de 32 filas y el umbral de microbatch-half de 960 filas. La importación requiere encadenar de forma recursiva la cadena base inmutable de runtime-manifest.json antes de este incremento, con revisiones de Hub fijadas, SHA256 e identidad de imagen para cada archivo; se verificaron los 878 hashes del runtime.

## Capacidades

- Ejecución de inferencia para los modelos GLM 5.3 Flash y DFlash2 en hardware ARM64 SM110 (NVIDIA Thor).
- Gestión de hasta ocho streams concurrentes.
- Ventana de petición de hasta 1.048.576 tokens y 2.662.400 slots de KV compartidos.
- Soporte de CUDA Graph con pools privados retenidos.
- Verificación de integridad mediante hashes SHA256 e identidad de imagen por archivo.
- Recuperación tras reinicio y desde SSD, según las pruebas descritas.
- Capacidades del modelo subyacente (texto, código, tool calling, agentes, multilingüismo): no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en clústeres ARM64 con NVIDIA Thor: el runtime está empaquetado específicamente para SM110 y dos nodos Thor, lo que permite poner en marcha inferencia en ese hardware sin compilar el stack desde cero.
- Servicio multiinquilino con ocho streams: la capacidad declarada de ocho flujos concurrentes encaja en escenarios de atención al cliente o asistentes internos con carga moderada y paralela.
- Procesamiento de documentos muy largos: la ventana de 1.048.576 tokens y los 2.662.400 slots de KV compartidos permiten manejar contextos extensos, como expedientes completos o bases de código, en una sola petición.
- Validación de integridad en producción: los hashes SHA256, las revisiones fijadas y la identidad de imagen permiten auditar el despliegue y garantizar que se ejecuta exactamente el artefacto aprobado.
- Recuperación ante fallos: las pruebas de reinicio y recuperación desde SSD documentadas respaldan despliegues con requisitos de continuidad.
- Medición y ajuste de rendimiento: la model card describe pruebas de prefill en frío con entrada fija, decodificación y cargas mixtas, útiles para calibrar latencia y throughput en el hardware objetivo.
- Evaluación controlada de los modelos GLM 5.3 Flash y DFlash2: al separar runtime y pesos, permite probar distintas versiones de pesos bajo el mismo entorno de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo menciona mediciones internas de prefill en frío con entrada fija, decodificación, tres ensayos de carga mixta, recuperación de 1M en frío y recuperación tras reinicio/SSD, sin cifras concretas de latencia o throughput.

## Requisitos de hardware

- Hardware objetivo: ARM64 SM110, dos nodos NVIDIA Thor con driver 595.78.
- VRAM estimada: no disponible (depende de los pesos, que se descargan por separado).
- GPU recomendadas: NVIDIA Thor (según la model card); no se documentan otras GPU compatibles.
- GPU de consumo: no disponible; el runtime está empaquetado para ARM64 SM110, no para arquitecturas x86 de consumo.
- Opciones de despliegue: importación del runtime mediante runtime-manifest.json con cadena base inmutable; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en cifras; solo se indica que se realizaron mediciones de prefill y decodificación.
- Almacenamiento: repositorio de 18,7 GB; los pesos se descargan aparte.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables ni especificaciones del modelo subyacente que permitan una comparación rigurosa de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo: el repositorio no contiene pesos, por lo que no puede usarse directamente para inferencia sin descargar GLM 5.3 Flash o DFlash2 por separado.
- Licencia "other": los pesos DFlash2 son no comerciales según la model card; es imprescindible revisar las licencias de los pesos antes de cualquier uso en producción.
- Compatibilidad restringida: diseñado para ARM64 SM110 y dos nodos NVIDIA Thor con driver 595.78; no se documenta soporte para otras plataformas.
- Dependencia de la cadena base: la importación exige la cadena base inmutable de runtime-manifest.json; un incremento aislado no es funcional.
- Sin datos de calidad: no hay benchmarks del modelo subyacente ni evaluación de sesgos o alucinación en la información disponible.
- Idiomas y cuantizaciones: no documentados.
- Adopción nula: cero descargas y cero likes en el momento de la consulta, sin validación comunitaria independiente.
- Las afirmaciones de pruebas (funcionales, de tokens de salida, de recuperación) provienen únicamente del autor y no se han verificado de forma externa.

## Enlaces

- Hugging Face: https://huggingface.co/manateelazycat/GLM-5.3-Flash-TensorFold-Runtime
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
