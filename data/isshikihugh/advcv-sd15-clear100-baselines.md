# IsshikiHugh/advcv-sd15-clear100-baselines

## Resumen

`advcv-sd15-clear100-baselines` es un repositorio de adaptadores de desaprendizaje (machine unlearning) para un modelo objetivo derivado de Stable Diffusion v1.5, denominado `LafouCC/advcv-sd15-clear100-target`. Lo publica el usuario IsshikiHugh en Hugging Face y se genera con el script `scripts/sd_baselines.py` del repositorio AdvCV_unlearn (commit `6f49245`). No es un modelo generativo nuevo ni un checkpoint completo: es una coleccion de deltas de pesos que, aplicados sobre las matrices `attn2.to_k` y `attn2.to_v` del modelo base, sustituyen al adaptador del modelo objetivo para eliminar la generacion de personas concretas (las "forgotten persons" del benchmark CLEAR-100).

El interes es metodologico: reune 41 configuraciones de hiperparametros para siete metodos de desaprendizaje (`uce`, `fmn`, `mace`, `salun`, `siss`, `esd`) evaluadas sobre 19 peticiones de validacion, mas una configuracion preliminar (`hp00`) sobre 8 peticiones de test. El repositorio pesa 31,7 GB y contiene 827 ficheros `.pt` de adaptadores en bf16 junto con un `manifest.json` que registra metodo, hiperparametros, peticion, personas olvidadas y latencia de cada fichero. Sirve como linea base reproducible para investigacion en unlearning de modelos de difusion texto-a-imagen, no para despliegue en produccion.

El estado declarado por el autor es explicito: los hiperparametros aun no se han seleccionado y los resultados de `test_default_hp` son preliminares, no un resultado ajustado. La licencia no esta indicada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de desaprendizaje sobre Stable Diffusion v1.5 (UNet con atencion cruzada); deltas en 32 matrices `attn2.to_k` / `attn2.to_v` |
| Parametros totales | No disponible (el adaptador modifica 32 matrices del UNet; no se indica el recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen; no hay ventana de contexto textual) |
| Tipos de cuantizacion | No disponible; los tensores se almacenan en bf16 |
| Idiomas soportados | No disponible (los prompts de SD v1.5 suelen ser en ingles; no se documenta) |
| Licencia | No disponible |
| Formato de pesos | `.pt` (PyTorch `torch.load` con `weights_only=True`); no hay safetensors ni GGUF |
| Modelo base | `stable-diffusion-v1-5/stable-diffusion-v1-5` en revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14` |
| Modelo objetivo | `LafouCC/advcv-sd15-clear100-target` |
| Tamano del repositorio | 31,7 GB |
| Numero de ficheros | 779 en `val_grid` + 48 en `test_default_hp` |

## Arquitectura y entrenamiento

El modelo base es Stable Diffusion v1.5, un modelo de difusion latente con UNet y atencion cruzada texto-imagen. Sobre ese UNet, el modelo objetivo incorpora un adaptador entrenado para generar un conjunto de personas concretas del benchmark CLEAR-100. Los ficheros de este repositorio contienen, para cada sitio de adaptacion, el delta completo respecto a los pesos base: `W_unlearned = W_base + adapter[site]`. Es decir, el adaptador sustituye al del modelo objetivo, no se suma sobre el.

Los adaptadores se generan con siete familias de metodos de desaprendizaje implementadas en AdvCV_unlearn: `uce` (con terminos `lam_r`, `lam_0` y `base_anchor`), `fmn` (pasos, learning rate y peso de retencion), `mace` (combinacion de `lam_r`, `lam_0`, pasos, lr y `ret_w`), `salun` (umbral de saliencia `top_p`, pasos, lr y `ret_w`), `siss` (pasos, lr y `beta`) y `esd` (pasos, lr, `eta` y `ret_w`). El barrido cubre 41 configuraciones de hiperparametros. Las implementaciones son las del propio repositorio, no las publicaciones oficiales de cada metodo, lo que conviene tener en cuenta al comparar resultados.

Detalles de reproducibilidad relevantes: en `val_grid` se fija `torch.manual_seed(0)` antes de cada ejecucion, mientras que `test_default_hp` no tiene semilla fija. En `salun` el umbral de saliencia se calcula con `torch.kthvalue` sobre los valores absolutos en float, porque `torch.quantile` falla con 19,17 millones de elementos. La latencia se midio en una RTX A6000.

## Capacidades

- Modificacion del comportamiento generativo del modelo objetivo para suprimir la generacion de las personas olvidadas del benchmark CLEAR-100.
- Generacion texto-a-imagen heredada del modelo base SD v1.5 cuando se aplican los adaptadores.
- Evaluacion comparativa de seis familias de metodos de desaprendizaje bajo un mismo protocolo y mismo modelo objetivo.
- Barrido controlado de hiperparametros (41 configuraciones) para estudiar sensibilidad de cada metodo.
- Trazabilidad por fichero: el `manifest.json` registra metodo, hiperparametros, peticion, personas olvidadas y latencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento: es un artefacto de investigacion sobre difusion, no un LLM.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Investigacion en machine unlearning: comparar la eficacia de `uce`, `fmn`, `mace`, `salun`, `siss` y `esd` sobre un mismo modelo objetivo y un mismo conjunto de peticiones, usando los 779 ficheros de `val_grid` como base reproducible.
- Seleccion de hiperparametros: recorrer las 41 configuraciones de `val_grid` para identificar que combinacion de `lam_r`, `lam_0`, `steps`, `lr`, `ret_w`, `top_p`, `beta` o `eta` ofrece mejor equilibrio entre olvido y retencion.
- Auditoria de privacidad en modelos de difusion: verificar si un adaptador elimina de forma efectiva la generacion de identidades concretas y con que coste en calidad de imagen.
- Reproduccion de experimentos: regenerar los adaptadores con `scripts/sd_baselines.py` en el commit indicado y contrastar latencias y resultados con los publicados.
- Estudio de latencia y coste computacional: el campo `latency_sec` del manifiesto permite comparar el coste de entrenamiento de cada metodo en una RTX A6000.
- Base para nuevas lineas base: servir como punto de partida para proponer metodos de unlearning alternativos y medirlos contra estas referencias con el mismo protocolo.
- Analisis de retencion: evaluar si los adaptadores degradan la capacidad general de SD v1.5 en prompts no relacionados con las personas olvidadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los hiperparametros no se han seleccionado y que `test_default_hp` es preliminar y no un resultado ajustado. No hay tablas de metricas (FID, CLIP score, precision de olvido, retencion) en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de adaptadores sobre SD v1.5, el requisito es el del modelo base completo (UNet, VAE y text encoder). No se proporciona una cifra concreta en la informacion disponible.
- GPU recomendadas: la latencia de generacion de los adaptadores se midio en una RTX A6000 (48 GB). Para inferencia con SD v1.5 son habituales GPUs con 8-24 GB, pero no se documenta el requisito exacto de este repositorio.
- Cabe en GPU de consumo: probablemente si, al ser SD v1.5, pero no se confirma en la informacion disponible.
- Opciones de despliegue: los ficheros son `.pt` cargados con `torch.load`; se integran en el flujo de AdvCV_unlearn colocandolos en `work/sd15/baselines/<method>/adapters/`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion en este formato).
- Latencia y throughput: solo se registra `latency_sec` por fichero en el manifiesto; no se publican cifras agregadas de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Metodos incluidos | Configuraciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `IsshikiHugh/advcv-sd15-clear100-baselines` | Adaptadores de unlearning | SD v1.5 | 6 familias (`uce`, `fmn`, `mace`, `salun`, `siss`, `esd`) | 41 | No disponible | Hugging Face |
| `LafouCC/advcv-sd15-clear100-target` | Modelo objetivo con adaptador | SD v1.5 | No aplica | No aplica | No disponible | Hugging Face |
| AdvCV_unlearn (repositorio) | Codigo de referencia | SD v1.5 | Implementaciones propias | Configurable | No disponible | GitHub |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Estado preliminar: los hiperparametros no estan seleccionados; `test_default_hp` no es un resultado ajustado y no debe presentarse como tal.
- Licencia no especificada: no se indica licencia del repositorio ni del modelo base en la informacion disponible, lo que impide confirmar condiciones de uso comercial.
- Implementaciones no oficiales: los metodos son las implementaciones del repositorio AdvCV_unlearn, no las publicaciones originales de cada autor, lo que puede introducir diferencias respecto a los resultados publicados.
- Semilla no fija en `test_default_hp`: los resultados de test no son estrictamente reproducibles bit a bit.
- Formato `.pt` con `torch.load`: requiere `weights_only=True` y precauciones de seguridad al cargar ficheros de terceros; no hay safetensors.
- Dependencia estricta del modelo base y su revision: los deltas solo son validos sobre `stable-diffusion-v1-5` en la revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`.
- Ambito limitado: el benchmark CLEAR-100 cubre un conjunto concreto de personas olvidadas; no se documenta su comportamiento fuera de ese conjunto.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al heredar SD v1.5, arrastra los sesgos del modelo base.
- No es un modelo de lenguaje: no admite contexto largo, tool calling ni agentes; cualquier uso en ese sentido es inadecuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IsshikiHugh/advcv-sd15-clear100-baselines
- Modelo objetivo: https://huggingface.co/LafouCC/advcv-sd15-clear100-target
- Repositorio de codigo AdvCV_unlearn: https://github.com/LafouCC/AdvCV_unlearn
- Modelo base Stable Diffusion v1.5: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
