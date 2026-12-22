# apus-ailab/APUS-Reflex4-GGUF-Q4_K_M

## Resumen

APUS-Reflex4-GGUF-Q4_K_M es una cuantizacion en formato GGUF (Q4_K_M) del modelo APUS-Reflex4-10M, publicado por apus-ailab. El paquete esta disenado para ejecutarse con llama.cpp y combina un GGUF principal orientado a generacion de texto con un runner que anade soporte para capturas de pantalla y seis fotogramas ordenados, con un enfoque declarado de toma de decisiones multimodal ("decision-making"). Los metadatos del Hub indican 55.518.065.792 parametros de pesos completos y un tamano de repositorio de 37,4 GB, lo que situa al modelo en la categoria de decenas de miles de millones de parametros.

El modelo se presenta en dos modos de operacion: T1, que puntua las opciones de forma inmediata, y T3, que revisa la evidencia en un bucle latente de seis ranuras. La model card lo describe como una "candidata privada" de 37,46 GB, con una ventana estandar de 4.096 tokens y un modo de documento largo experimental; el autor advierte explicitamente de que ni la variante de 1M ni la de 10M han sido validadas de extremo a extremo y que una prueba de recuperacion con 64K devolvio una respuesta incorrecta. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base APUS-Reflex4-10M; inferencia via llama.cpp/GGUF) |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens en peticiones estandar; modo de documento largo experimental (sin validar a 1M ni 10M) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf); pesos fuente en el repositorio base APUS-Reflex4-10M |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base APUS-Reflex4-10M: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni se indican el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO. Los unicos datos estructurales provienen de los metadatos y de la model card: 55.518.065.792 parametros de pesos completos, un modelo base identificado como APUS-Reflex4-10M (relacion "quantized") y una cuantizacion Q4_K_M para llama.cpp.

La innovacion tecnica destacada por el autor es el esquema de dos niveles de decision: T1 puntua las opciones de forma inmediata y T3 revisa la evidencia en un bucle latente de seis ranuras. El runner incluido en el paquete admite texto, capturas de pantalla y seis fotogramas ordenados, lo que sugiere un componente multimodal orientado a evaluacion de opciones y toma de decisiones. No se dispone de informacion sobre metodos de decodificacion especulativa, atencion lineal u otras optimizaciones.

## Capacidades

- Generacion de texto en ingles y chino.
- Toma de decisiones con puntuacion relativa de opciones (modo T1, inmediato).
- Revision de evidencia en bucle latente de seis ranuras (modo T3, profundidad configurable via `--depth`).
- Entrada multimodal en el runner incluido: texto, capturas de pantalla y seis fotogramas ordenados.
- Consulta sobre documentos largos en modo experimental (`quickstart.sh memory`), con la pregunta al final del documento.
- Compatibilidad con endpoints (`endpoints_compatible`) y uso conversacional.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible explicitamente; el bucle latente de T3 es el mecanismo mas cercano descrito.
- Modo "thinking" o etiquetas think: no disponible.

## Casos de uso

- Evaluacion de opciones con restricciones: el ejemplo de la model card plantea elegir entre dos opciones con un presupuesto de 20 (A cuesta 18, B cuesta 24; resultado esperado A). El modelo puntua las alternativas de forma relativa, lo que encaja en sistemas de recomendacion con restricciones numericas.
- Revision de decisiones con evidencia adicional: el modo T3 permite revisar la evidencia en un bucle latente de seis ranuras antes de emitir la puntuacion final, util en flujos donde una primera respuesta rapida no es suficiente.
- Analisis de capturas de pantalla: el runner admite imagenes de pantalla, lo que permite evaluar interfaces, comparar estados de una UI o verificar opciones mostradas en una aplicacion.
- Procesamiento de secuencias de video cortas: con seis fotogramas ordenados como entrada, el modelo puede evaluar evolucion de escenas o comparar estados sucesivos en tareas de decision.
- Consulta sobre documentos extensos (experimental): el modo `memory` permite formular una pregunta al final de un documento largo; debe tratarse como funcion experimental dado que el autor reporta un fallo en la prueba de recuperacion a 64K.
- Despliegue local con llama.cpp: al estar en GGUF Q4_K_M, el paquete puede ejecutarse en infraestructura local sin dependencia de API, con scripts de verificacion, instalacion y generacion incluidos.
- Prototipado de sistemas de decision conversacionales: la combinacion de etiqueta conversacional y endpoints compatibles facilita integrarlo en pipelines de chat con evaluacion de alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica referencia cuantitativa es la advertencia del autor de que una prueba de recuperacion con 64K devolvio una respuesta incorrecta y que las variantes de 1M y 10M no han sido validadas de extremo a extremo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 37,4 GB y la model card indica 37,46 GB para el paquete Q4_K_M; se requiere VRAM o memoria del orden de esa cifra para cargar los pesos, mas el margen del contexto (4.096 tokens estandar).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano de pesos, el modelo exige GPU de clase数据中心 (A100/H100 de 80 GB o similares) o configuraciones multi-GPU.
- GPU de consumo: no cabe en GPUs de consumo tipicas (24 GB o menos) a esta cuantizacion; no se dispone de datos sobre cuantizaciones menores.
- Opciones de despliegue: llama.cpp (formato GGUF, libreria declarada), con scripts `quickstart.sh` para verify, setup, generate, check, decide y memory. Otros motores (vLLM, Ollama, TGI) no estan documentados en la informacion disponible.
- Requisitos de entorno: Python 3.12, Bash, HF CLI, CMake, compilador C++17 y curl; la instalacion requiere conexion de red y la inferencia se ejecuta en local. Se recomienda almacenamiento temporal suficiente para el modo `memory`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base que permitan una comparativa rigurosa con alternativas de la misma categoria. La informacion disponible no identifica modelos comparables.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| APUS-Reflex4-GGUF-Q4_K_M | 55.518.065.792 (pesos completos) | 4.096 tokens (modo largo experimental) | Apache 2.0 | Repositorio GGUF en Hugging Face (647 descargas) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El autor califica el modelo como "candidata privada" y advierte de que ni la variante de 1M ni la de 10M han sido validadas de extremo a extremo.
- El modo de documento largo es experimental; una prueba de recuperacion a 64K devolvio una respuesta incorrecta.
- La ventana de contexto estandar es de solo 4.096 tokens, lo que limita conversaciones y documentos extensos fuera del modo experimental.
- Solo se declaran ingles y chino; no hay soporte multilingue documentado.
- No se han publicado benchmarks, por lo que el rendimiento real no puede verificarse.
- La cuantizacion Q4_K_M introduce perdida de precision frente a los pesos fuente; no se documenta el impacto en calidad.
- El uso comercial esta permitido por la licencia Apache 2.0, pero el estado no validado del modelo y su caracter experimental aconsejan no llevarlo a produccion sin evaluacion propia.
- La model card incluye avisos de revisar los scripts antes de ejecutarlos y de que la instalacion requiere red; el paquete incluye avisos de licencia de ms-swift y sumas de verificacion SHA256.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/apus-ailab/APUS-Reflex4-GGUF-Q4_K_M
- Modelo base: https://huggingface.co/apus-ailab/APUS-Reflex4-10M
- Pesos fuente (revision concreta): https://huggingface.co/apus-ailab/APUS-Reflex4-10M/tree/9a7d48843a38a92656bb952a3e4e847f3b6546db
- README en chino: README_zh.md (referenciado en la model card)
- Licencia: LICENSE (referenciado en la model card)
- Avisos de ms-swift: runtime/LICENSE-ms-swift (referenciado en la model card)
- Sumas de verificacion: SHA256SUMS (referenciado en la model card)
- Ejemplos incluidos: examples/smoke.jsonl y examples/vision.jsonl (referenciados en la model card)
