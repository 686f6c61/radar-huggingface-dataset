# fraQtl/fraqtl-sm80-runtime

## Resumen

`fraQtl/fraqtl-sm80-runtime` no es un modelo de lenguaje, sino una wheel binaria precompilada del runtime `fraqtl` para vLLM, orientada a reproducir los resultados publicados (receipts) de compresion de KV-cache del proyecto fraQtl sobre una GPU A100. El paquete incluye el kernel CUDA compilado como binario SM80 (`fraqtl/_native/libggml-cuda.so`) y la capa de integracion con vLLM en Python, pero no distribuye codigo fuente del kernel ni el codigo de calibracion que genera las eigenbases.

Su relevancia es acotada y muy especifica: sirve para verificar de forma independiente que las cifras de velocidad y recuperacion (needle-in-a-haystack) declaradas por fraQtl son reproducibles en el entorno exacto que el autor documenta (vLLM 0.20.2, CUDA 12.4, Python 3.11, A100). No es un lanzamiento de proposito general, no soporta otras GPU y no incluye pesos de ningun modelo: el repo ocupa 1,0 GB y su contenido son artefactos de build y scripts de reproduccion.

El interes practico para desarrolladores e investigadores es doble: por un lado, permite auditar una tecnica propietaria de compresion de KV-cache sin acceso al codigo fuente; por otro, ilustra un patron de distribucion poco habitual (binario opaco mas receipts reproducibles) que conviene evaluar con cautela antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (runtime de inferencia, no modelo); kernel CUDA propietario para compresion de KV-cache integrado en vLLM |
| Parametros totales | no aplica (no contiene pesos de modelo) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (los receipts se ejecutan a 8K y 32K sobre el modelo calibrado) |
| Tipos de cuantizacion | no disponible como cuantizacion de pesos; el runtime opera con KV en fp16 y fp8-KV en las comparativas publicadas |
| Idiomas soportados | no disponible |
| Licencia | propietaria, `fraqtl-verification` (instalacion y ejecucion libres para verificacion y evaluacion; prohibida la ingenieria inversa) |
| Formato de pesos | no aplica; distribucion como wheel Python (`fraqtl_runtime-*.whl`) con `libggml-cuda.so` compilado para SM80 |

## Arquitectura y entrenamiento

El artefacto es un runtime de atencion para vLLM que implementa compresion de KV-cache basada en eigenbases calculadas fuera de la wheel. La parte distribuida como binario es el kernel CUDA compilado exclusivamente para SM80 (A100); la parte en Python es la capa de orquestacion (backend de atencion, adaptadores de modelo, lectores de sidecar) y debe permanecer trazable por `torch.compile`, ya que de lo contrario el motor reserva un pool de KV menor que el usado en los receipts. El resto de modulos de runtime se distribuyen como binarios compilados con Cython.

No hay entrenamiento ni ajuste de pesos implicado: el modelo sobre el que se aplica la tecnica es externo (los receipts usan `mistral-7b-instruct-v0.3` con sidecars calibrados publicados por el mismo autor). La innovacion tecnica declarada es la compresion de KV-cache con eigenbases calibradas y su empaquetado como plugin de vLLM auto-registrado mediante el entry point `vllm.general_plugins`, de modo que el backend queda disponible en cada proceso worker tras `pip install`. El build incluye un `wheel_build_receipt.json` con sha256, auditoria de fuga de codigo fuente y lista de modulos.

## Capacidades

- Proporciona un backend de atencion con KV-cache comprimida para vLLM sobre A100 (SM80).
- Reproduce la comparativa de tres brazos declarada por el autor: fraQtl D2 frente a fp16 y fp8-KV, a 8K y 32K de contexto.
- Incluye una puerta de validacion needle-in-a-haystack por brazo, con recuperacion verificada pero no bit-identica.
- Auto-registro como plugin de vLLM mediante `vllm.general_plugins`, sin configuracion manual del backend.
- Script de reproduccion en un solo comando (`fraqtl_repro_receipts.py`) sobre Modal, con instalacion de la wheel y descarga de sidecars calibrados.
- No ofrece generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues por si mismo: esas capacidades dependen del modelo servido por vLLM.

## Casos de uso

- Verificacion de receipts de compresion de KV-cache: un investigador instala la wheel en una A100 alquilada y ejecuta el script de Modal para comprobar que las cifras de velocidad y recuperacion publicadas se sostienen en su entorno, con un coste declarado de unos 15 dolares.
- Auditoria de una tecnica propietaria: permite medir el comportamiento real del kernel (calidad de recuperacion NIAH, latencia de decode a batch 1) sin disponer del codigo fuente, como paso previo a decidir si se adopta la version completa.
- Evaluacion de proveedores: un equipo que considere licenciar fraQtl puede usar la wheel para validar la tecnologia en su propio hardware A100 antes de negociar, comparando los tres brazos en sus propios prompts.
- Benchmarking interno de serving: sirve como referencia de latencia y throughput a batch 1 y contexto largo para contrastar con otras estrategias de KV-cache (fp8-KV, cuantizacion de KV, offloading) en el mismo stack vLLM 0.20.2.
- Reproducibilidad de publicaciones: util para revisores o pares que quieran replicar tablas de un articulo o informe tecnico sobre compresion de KV sin reconstruir el entorno desde cero.
- Formacion de equipos de infraestructura: el patron plugin de vLLM mas sidecars calibrados sirve como ejemplo didactico de integracion de kernels propietarios en pipelines de inferencia abiertos.
- Pruebas de regresion de despliegue: fijar la version exacta (vLLM 0.20.2, CUDA 12.4, Python 3.11) permite usar la wheel como entorno de referencia congelado para comparar futuras versiones del runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona tablas de velocidad a batch 1 y validacion NIAH a 8K y 32K, pero no incluye cifras numericas en el texto proporcionado.

## Requisitos de hardware

- GPU: exclusivamente NVIDIA A100 (SM80). El binario no funciona en H100, L4 ni GPU de consumo.
- VRAM: no disponible como cifra concreta; depende del modelo servido y del pool de KV configurado. Los receipts se ejecutan sobre `mistral-7b-instruct-v0.3` a 8K y 32K.
- No cabe en GPU de consumo: la compilacion SM80 y la restriccion de hardware lo impiden explicitamente.
- Stack obligatorio: vLLM 0.20.2, CUDA 12.4, Python 3.11. Otras versiones no estan soportadas.
- Despliegue: instalacion via `pip` de la wheel, con auto-registro como plugin de vLLM. El flujo de reproduccion recomendado usa Modal (`pip install modal`, `modal setup`, secreto `HF_TOKEN` y `modal run fraqtl_repro_receipts.py`).
- Latencia y throughput: no disponibles en la informacion proporcionada; las filas de velocidad publicadas corresponden a decode a batch 1.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de lenguaje, por lo que no procede compararlo con LLM. Como runtime de compresion de KV-cache, las alternativas habituales serian fp8-KV nativo de vLLM, cuantizacion de KV (KIVI, KVQuant) u offloading de KV, pero no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo: no genera texto ni ofrece ninguna capacidad cognitiva por si mismo; solo acelera y comprime el KV-cache del modelo que sirva vLLM.
- Bloqueo de hardware y software: solo A100, solo vLLM 0.20.2, solo CUDA 12.4, solo Python 3.11. Cualquier otro entorno queda fuera de soporte.
- Caja negra parcial: el kernel CUDA y varios modulos de runtime se distribuyen como binarios sin codigo fuente; la logica de calibracion de eigenbases no esta incluida en ninguna forma.
- Licencia propietaria `fraqtl-verification`: permite instalar y ejecutar para verificacion y evaluacion, pero prohibe la ingenieria inversa. No se declara permiso de uso comercial en produccion; conviene revisar el fichero LICENSE antes de cualquier despliegue.
- Recuperacion NIAH verificada pero no bit-identica: la fidelidad respecto a fp16 no es exacta, lo que puede importar en tareas de recuperacion estricta.
- Las cifras de velocidad publicadas son a batch 1; no hay datos de throughput a lotes grandes en la informacion disponible.
- El pool de KV depende de que la capa Python siga siendo trazable por `torch.compile`; si se rompe esa trazabilidad, el motor reserva menos KV del usado en los receipts y los resultados dejan de ser comparables.
- Sin datos de sesgos ni de alucinacion propios: dependen enteramente del modelo servido.
- Proyecto con muy poca traccion (9 descargas, 0 likes) y fecha de creacion futura respecto a los estandares habituales; tratar como artefacto de verificacion, no como dependencia estable de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fraQtl/fraqtl-sm80-runtime
- Sidecars calibrados de Mistral 7B: https://huggingface.co/fraQtl/mistral-7b-instruct-v0.3-kv-sidecars
- Gemma-4-E2B-it Hi-Fi GGUF: https://huggingface.co/fraQtl/Gemma-4-E2B-it-Hi-Fi-GGUF
- Llama-3.1-8B-Instruct Hi-Fi GGUF: https://huggingface.co/fraQtl/Llama-3.1-8B-Instruct-Hi-Fi-GGUF
- Llama-3.2-1B-Instruct Hi-Fi GGUF (draft pair): https://huggingface.co/fraQtl/Llama-3.2-1B-Instruct-Hi-Fi-GGUF
- Qwen3.6-35B-A3B Hi-Fi GGUF: https://huggingface.co/fraQtl/Qwen3.6-35B-A3B-Hi-Fi-GGUF
- Pagina de organizacion: https://huggingface.co/fraQtl
