# fijam/ik_llama-IQ4_NT

## Resumen

`fijam/ik_llama-IQ4_NT` es un repositorio de cuantizaciones GGUF experimentales creado por el usuario fijam para el motor de inferencia `ik_llama.cpp`. No se trata de un modelo entrenado, sino de artefactos de cuantizacion que aplican el prototipo de formato IQ4_NT, una representacion de 4 bits basada en enrejado de nibbles (nibble-trellis) descrita en el PR 2978 del repositorio de ikawrakow. El repositorio empaqueta dos modelos base: Qwen3.8-27B y Llama-3.1-8B-Instruct, ambos convertidos a este formato propietario con pesos de aproximadamente 4,2-4,3 bits por parametro.

El interes tecnico radica en que IQ4_NT busca mejorar la relacion calidad/tamano frente a las cuantizaciones K-quant tradicionales en el rango de 4 bits, incorporando tensores con "companeros de columna exacta" y usando matrices de importancia (imatrix) para guiar la cuantizacion. Los ficheros solo cargan en compilaciones de ik_llama.cpp que incluyan el PR 2978, por lo que no son compatibles con llama.cpp upstream ni con Ollama.

El repositorio tiene 5.670 descargas y 2 likes, con un tamano total de 77,4 GB. Los pesos declarados en safetensors suman 26.127.032.832 parametros, cifra que corresponde al modelo Qwen3.8-27B y no a Llama-3.1-8B. Este tipo de publicacion es relevante para investigadores que evaluan formatos de cuantizacion de bajo bit y para desarrolladores que quieren probar el motor ik_llama.cpp con modelos de 27B en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelos base Qwen3.8-27B y Llama-3.1-8B-Instruct); formato de pesos IQ4_NT (nibble-trellis de 4 bits) |
| Parametros totales | 26.127.032.832 (Qwen3.8-27B); Llama-3.1-8B-Instruct: aproximadamente 8.000 millones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NT (formato v2 y v1 obsoleto), IQ5_K en `attn_v`, Q6_K en `output`, IQ4_KS en `token_embd` |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | GGUF (exclusivo de ik_llama.cpp con PR 2978) |

## Arquitectura y entrenamiento

Los modelos subyacentes son transformers decoder-only: Llama-3.1-8B-Instruct de Meta y Qwen3.8-27B de Alibaba. El autor no aporta informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion (RLHF/DPO) de estos modelos base; esa informacion debe consultarse en las model cards originales.

La innovacion del repositorio es el formato de cuantizacion IQ4_NT, un prototipo de 4 bits con estructura de enrejado de nibbles. Segun la model card, los ficheros v2 de Qwen3.8-27B contienen 487 tensores en IQ4_NT, de los cuales 480 incluyen companeros de columna exacta, mientras que `attn_v` se mantiene en IQ5_K, `output` en Q6_K y `token_embd` en IQ4_KS. El resultado es un peso medio de 4,22 bits por parametro y un fichero de 14,40 GB. Para Llama-3.1-8B-Instruct, los 192 tensores IQ4_NT tienen todos companeros de columna exacta, con 4,29 bits por parametro y 4,31 GB. La cuantizacion se guia mediante matrices de importancia: la de Qwen proviene de Joel Farthing (ji-farthing) y la de Llama de Unsloth. No se documentan tecnicas de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional, heredada de los modelos base Llama-3.1-8B-Instruct y Qwen3.8-27B.
- Razonamiento, codigo y matematicas segun las capacidades de cada modelo base (no verificadas en esta ficha).
- Soporte de tool calling y function calling: depende del modelo base y de la plantilla de chat usada en ik_llama.cpp; no se documenta en la model card.
- Capacidades de agente y razonamiento multi-paso: la imatrix de Qwen se denomina "agentic", lo que sugiere un perfil de calibracion orientado a uso agentico, aunque no se aportan detalles.
- Capacidades multilingues: no disponibles.
- Capacidad especial: ninguna propia del repositorio; el valor anadido es el formato de cuantizacion IQ4_NT.

## Casos de uso

- Evaluacion de formatos de cuantizacion: investigadores pueden comparar IQ4_NT v2 contra IQ4_K, Q4_K_M o Q5_K_M sobre el mismo modelo base para medir perplejidad y calidad en tareas concretas.
- Despliegue de Qwen3.8-27B en GPU de consumo: con 14,40 GB de pesos, el modelo cabe en tarjetas de 16 GB o mas (RTX 4080, 4090, A4000) usando ik_llama.cpp con backend CUDA, liberando el resto de VRAM para cache KV.
- Pruebas de inferencia en CPU con AVX-512 VNNI: el repositorio documenta compilacion especifica para CPU con `-DGGML_NATIVE=ON`, lo que permite ejecutar el modelo de 27B en servidores sin GPU a velocidades reducidas.
- Benchmarking de motores: comparar el rendimiento de ik_llama.cpp frente a llama.cpp upstream en el mismo hardware y modelo, aislando el efecto del formato y del motor.
- Prototipado de asistentes conversacionales: Llama-3.1-8B-Instruct en 4,31 GB cabe en GPUs de 6-8 GB y sirve para desarrollar pipelines de chat antes de migrar a modelos mayores.
- Validacion de matrices de importancia: comprobar el impacto de la imatrix agentica de Qwen frente a calibraciones genericas en tareas de tool calling y razonamiento multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el PR 2978 contiene "las medidas", pero no se incluyen cifras de perplejidad, MMLU, HumanEval ni GSM8K en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para Qwen3.8-27B-IQ4_NT-v2: aproximadamente 14,4 GB solo para pesos; con cache KV y overhead, se recomienda 18-24 GB para contextos moderados.
- VRAM estimada para Llama-3.1-8B-Instruct-IQ4_NT-v2: aproximadamente 4,3 GB para pesos; 8 GB permiten contextos amplios.
- GPU recomendadas: para el 27B, RTX 4090 (24 GB), RTX 4080 (16 GB, justo), A6000, A100 o H100; para el 8B, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070.
- Cabe en GPU de consumo: si, el 8B en practicamente cualquier GPU moderna; el 27B en RTX 4080/4090 y modelos con 16 GB o mas, con margen limitado.
- Opciones de despliegue: exclusivamente ik_llama.cpp compilado con el PR 2978. No es compatible con llama.cpp upstream, Ollama, vLLM, TGI ni LM Studio.
- Compilacion documentada: `-DGGML_NATIVE=ON` para CPU con AVX-512 VNNI; `-DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES="86;89"` para Ampere y Ada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| fijam/ik_llama-IQ4_NT (Qwen3.8-27B) | 26,1 B | no disponible | GGUF IQ4_NT (4,22 bpw) | llama3.1 | Solo ik_llama.cpp PR 2978 |
| Qwen3.8-27B original | 26,1 B | no disponible | safetensors | no disponible | Ecosistema estandar |
| Llama-3.1-8B-Instruct (Unsloth GGUF) | 8 B | 128K (segun model card original) | GGUF Q4_K_M, Q5_K_M | llama3.1 | llama.cpp, Ollama, LM Studio |
| Llama-3.1-8B-Instruct original | 8 B | 128K | safetensors | llama3.1 | vLLM, TGI, transformers |

La diferencia clave frente a las cuantizaciones convencionales es la incompatibilidad del formato IQ4_NT con el ecosistema estandar, compensada por una densidad de bits ligeramente inferior (4,22 frente a 4,5-4,8 bpw de Q4_K_M) y el uso de companeros de columna exacta para preservar precision.

## Limitaciones y advertencias

- Compatibilidad restringida: los ficheros solo cargan en ik_llama.cpp compilado con el PR 2978; cualquier otro motor fallara al leer los tensores IQ4_NT.
- Formato v1 obsoleto: los ficheros sin sufijo `-v2` estan supersedidos y no deben usarse con la version actual del PR.
- Licencia llama3.1: aunque el repositorio incluye pesos de Qwen, la licencia declarada es la de Llama 3.1, lo que genera ambiguedad legal sobre el uso comercial del modelo Qwen cuantizado. Verificar con el autor y con las licencias de los modelos base antes de produccion.
- Modelo base no verificado: Qwen3.8-27B no es un identificador ampliamente conocido; conviene confirmar su procedencia y licencia original.
- Riesgo de alucinacion: inherente a los modelos base; la cuantizacion a 4 bits puede incrementar ligeramente la degradacion en tareas de razonamiento largo.
- Sin datos de benchmarks: no hay evidencia publicada en el repositorio sobre la perdida de calidad frente a los modelos originales en precision completa.
- Idiomas no declarados: no se especifica cobertura multilingue.
- Proyecto experimental: 2 likes y un unico autor; sin garantias de mantenimiento ni soporte.
- Estado del PR: al depender de un pull request no fusionado, cambios futuros en ik_llama.cpp pueden romper la compatibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fijam/ik_llama-IQ4_NT
- Motor ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp
- PR del formato IQ4_NT: https://github.com/ikawrakow/ik_llama.cpp/pull/2978
- Imatrix de Qwen (ji-farthing): https://huggingface.co/ji-farthing/Qwen3.8-27B-ik-llama-GGUF/blob/main/qwen38-27b-agentic.imatrix
- Imatrix de Llama (Unsloth): https://huggingface.co/unsloth/Llama-3.1-8B-Instruct-GGUF
- Modelo base Llama-3.1-8B-Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
