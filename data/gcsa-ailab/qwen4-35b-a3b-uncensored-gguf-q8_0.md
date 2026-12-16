# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF-Q8_0 es una cuantizacion en formato GGUF (precision Q8_0) del modelo Qwen4-35B-A3B-Uncensored, publicado por GCSA-AiLab. Se trata de un modelo de lenguaje de arquitectura Mixture of Experts (MoE) derivado de la familia Qwen4, con 55.518.065.792 parametros totales en los pesos (segun metadatos del Hub) y una nomenclatura que indica 35B de parametros totales y 3B activos por token. El modelo ha sido modificado para reducir el comportamiento de rechazo ("uncensored"), lo que segun el propio autor puede debilitar las salvaguardas de seguridad.

El repositorio contiene exclusivamente los ficheros GGUF cuantizados en Q8_0, divididos en 21 partes (aproximadamente 46,355 GiB de descarga) mas un proyector de vision (`mmproj`) que habilita la entrada de imagenes. La licencia declarada es Apache-2.0 y los idiomas soportados son ingles y chino. Es relevante para desarrolladores que necesitan ejecutar un modelo MoE grande en infraestructura local con backend GGUF (llama.cpp, oMLX y similares) y que requieren capacidades multimodales, aunque su naturaleza "uncensored" exige evaluacion de seguridad previa a cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia Qwen4 (tag `mixture-of-experts`, `qwen4`) |
| Parametros totales | 55.518.065.792 (pesos completos segun metadatos del Hub); nomenclatura 35B totales |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (este repositorio); el autor menciona PLE IQ4_NL y HC en otros ficheros del repositorio original |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (21 particiones Q8_0 + proyector de vision `mmproj` Q8_0; ficheros MTP opcionales en el repo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts (MoE) de la familia Qwen4, con 55.518.065.792 parametros totales y 3B activos por token segun la nomenclatura A3B. La model card menciona requisitos de runtime especificos: soporte para `qwen4exp`, el tokenizador nativo, PLE IQ4_NL y HC, lo que indica innovaciones propietarias en la capa de tokenizacion y en el tratamiento de expertos que requieren backends compatibles. El repositorio incluye un proyector de vision (`mmproj`), lo que confirma capacidad multimodal de entrada de imagenes, y ficheros MTP (Multi-Token Prediction) opcionales que sugieren decodificacion especulativa o prediccion multi-token para acelerar la inferencia cuando el runtime los soporta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "Uncensored" indica una modificacion del comportamiento de rechazo respecto al modelo base, pero la model card no detalla la metodologia de ajuste (fine-tuning, abliteration u otra). El modelo base es GCSA-AiLab/Qwen4-35B-A3B-Uncensored, y este repositorio es una cuantizacion Q8_0 del mismo.

## Capacidades

- Generacion de texto conversacional en ingles y chino (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades inherentes a la familia Qwen4, aunque no se documentan resultados especificos.
- Entrada de imagenes mediante el proyector de vision `mmproj-Qwen4-35B-A3B-Uncensored-Q8_0.gguf` incluido en el repositorio.
- Decodificacion acelerada mediante ficheros MTP opcionales (Multi-Token Prediction) si el runtime los soporta.
- Comportamiento "uncensored": menor tasa de rechazos ante solicitudes que el modelo base declinaria.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles y chino segun los metadatos.

## Casos de uso

- Inferencia local de un MoE grande en hardware con suficiente VRAM o RAM: el formato GGUF Q8_0 permite ejecutar el modelo con llama.cpp u oMLX en estaciones de trabajo con 48-64 GB de memoria, aprovechando que solo 3B parametros estan activos por token para reducir el coste computacional por paso.
- Procesamiento de documentos con imagenes: el proyector de vision incluido permite extraer informacion de capturas, diagramas o documentos escaneados en flujos de extraccion de datos, combinando entrada multimodal con generacion de texto en ingles o chino.
- Investigacion sobre comportamiento de modelos sin censura: util para estudiar tasas de rechazo, sesgos y diferencias de comportamiento frente al modelo base en entornos controlados de evaluacion de seguridad.
- Generacion de codigo en pipelines internos: la arquitectura MoE con 3B activos ofrece un equilibrio entre calidad y coste de inferencia adecuado para autocompletado y generacion de codigo en herramientas de desarrollo, siempre que se valide la calidad de salida.
- Traduccion y asistencia bilingue ingles-chino: el soporte nativo de ambos idiomas lo hace adecuado para tareas de traduccion, resumen y atencion al cliente en entornos que operen en esos dos idiomas.
- Experimentacion con decodificacion especulativa: los ficheros MTP opcionales permiten evaluar tecnicas de prediccion multi-token en backends compatibles, midiendo mejoras de throughput frente a decodificacion autoregresiva estandar.
- Fine-tuning y destilacion: al estar bajo Apache-2.0 y en formato GGUF, puede servir como base para experimentos de ajuste o como referencia de cuantizacion Q8_0 de un MoE de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa aproximadamente 46,355 GiB en disco para los pesos Q8_0 (21 particiones) mas el proyector de vision; se necesita memoria suficiente para cargar los pesos completos mas el overhead de contexto y runtime, por lo que se recomienda un minimo de 48-64 GB de memoria total (VRAM o RAM combinada con offloading).
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo, GPUs de 48 GB o mas (A6000, L40S, A100 80GB, H100) o configuraciones multi-GPU son las opciones realistas para carga completa en VRAM.
- Cabe en consumer GPU: no en una unica GPU de consumo (24 GB o menos) para Q8_0 completo; seria necesario offloading a RAM del sistema o recurrir a cuantizaciones mas agresivas (IQ4_NL mencionada por el autor) en el repositorio original.
- Opciones de despliegue: llama.cpp y oMLX (mencionado explicitamente en la model card); el runtime debe soportar `qwen4exp`, el tokenizador nativo, PLE IQ4_NL y HC. No se menciona soporte de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0 | 55,5B totales / 3B activos | no disponible | Apache-2.0 | GGUF Q8_0 | Este modelo; multimodal via mmproj; uncensored |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored | 55,5B totales / 3B activos | no disponible | Apache-2.0 | safetensors (repo base) | Modelo base sin cuantizar del que deriva este repositorio |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF | 55,5B totales / 3B activos | no disponible | Apache-2.0 | GGUF (multiples precisiones) | Repositorio GGUF original con PLE IQ4_NL, HC y ficheros MTP |

No se dispone de informacion sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es "uncensored": el autor advierte explicitamente de que los cambios en el comportamiento de rechazo pueden debilitar las salvaguardas. Es imprescindible revisar la calidad y seguridad de las salidas antes de cualquier uso en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion; al ser un modelo modificado, el comportamiento puede diferir del Qwen4 original.
- Idiomas limitados a ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Longitud de contexto no disponible: no se puede garantizar el rendimiento en conversaciones o documentos largos sin verificacion previa.
- Requisitos de runtime especificos (`qwen4exp`, tokenizador nativo, PLE IQ4_NL, HC): backends genericos como llama.cpp estandar pueden no soportar el modelo sin compilaciones especificas; la model card advierte de que una descarga correcta no garantiza que el backend pueda ejecutarlo.
- Licencia Apache-2.0: permite uso comercial, pero deben conservarse los avisos de licencia, copyright y atribucion al redistribuir; el software de runtime tiene sus propios terminos.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, por lo que no hay evidencia comunitaria de calidad ni de estabilidad en produccion.
- Uso prohibido para causar dano o infringir la ley segun el propio autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0
- Modelo base: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored
- Repositorio GGUF original: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF
- Fichero MTP opcional: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/blob/6584eacf216cd04ff6a232e527df991f7140a60b/mtp/mtp-Qwen4-35B-A3B-Uncensored-Q8_0.gguf
- Guia original (README): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/blob/6584eacf216cd04ff6a232e527df991f7140a60b/README.md
- Ficheros fuente (commit 6584eacf): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF/tree/6584eacf216cd04ff6a232e527df991f7140a60b
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF-Q8_0/blob/main/docs/zh-CN.md
