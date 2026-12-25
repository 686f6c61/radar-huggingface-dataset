# infosave/cmf

## Resumen

`infosave/cmf` no es un modelo de lenguaje, sino la pagina frontal del formato **CMF (Cortiq Model Format)**, un contenedor de pesos cuantizados desarrollado por el usuario `infosave`. El repositorio aloja la especificacion normativa del formato y el indice de modelos publicados en el, pero no contiene pesos propios. La libreria asociada es `cortiq`, un runtime escrito en Rust sin dependencias de PyTorch, CUDA ni toolchain de C++.

La propuesta de CMF es empaquetar en un unico archivo los pesos cuantizados, el tokenizador, la plantilla de chat, hashes por tensor y una firma Ed25519 opcional, de modo que el archivo se pueda mapear en memoria directamente desde disco. El runtime funciona en CPU en cualquier plataforma y en GPU a traves de wgpu (Vulkan, DX12, Metal). El formato tambien soporta modelos generativos de imagen y video con audio sincronizado en el mismo contenedor.

Resulta relevante para desarrolladores que quieran desplegar modelos en entornos sin stack de Python ML o en dispositivos moviles (Android e iOS), y para quienes necesiten un formato autocontenido y verificable. La informacion disponible no especifica parametros, contexto ni benchmarks de un modelo concreto, ya que este repositorio es un indice de formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de formato, no de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Escalera de cuantizacion documentada en `FORMATS.md`: `q4tp`, `q2tp`, `q1t`, `q8`, `q8_2f`, y otros; se indica que un contenedor de video decide la precision por familia de tensores |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.cmf` (Cortiq Model Format); el runtime puede convertir checkpoints de Hugging Face con `cortiq convert` |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: `infosave/cmf` es la especificacion y el indice del formato, no un checkpoint entrenado. El documento `SPEC.md` define un contenedor tipo *envelope* con cabecera navegable, campos desconocidos ignorados y crecimiento aditivo, de forma que un archivo escrito hoy sigue siendo legible en versiones futuras; `cortiq verify` verifica hashes por tensor como contrato de integridad.

El formato incorpora dos caracteristicas tecnicas destacadas. La primera es la conversion con `--o1`, que sustituye la atencion softmax de una capa por un operador de streaming con estado de tamano fijo (claves ancla exactas, ventana reciente exacta y un *sketch* de puntos de referencia para lo mas antiguo bajo un denominador comun); los pesos permanecen identicos byte a byte y la bandera solo anade una pista en la cabecera. La segunda es el soporte de *masks* por tarea (subconjuntos activos de pesos compartidos) y de un *swarm* de especialistas que comparten un mismo backbone y se seleccionan en tiempo de carga.

## Capacidades

- Ejecucion de modelos LLM en CPU en multiples plataformas y en GPU mediante wgpu (Vulkan, DX12, Metal).
- Empaquetado autocontenido: pesos, tokenizador y plantilla de chat en un solo archivo `.cmf`.
- Verificacion de integridad por tensor con `cortiq verify` y firma Ed25519 opcional.
- Conversion de checkpoints de Hugging Face a CMF con un comando y sin Python: `cortiq convert --model ... --quant q8 --output ...`.
- Macros de inferencia con `cortiq run` y atencion de estado fijo mediante `--o1`.
- Generacion de imagen con `cortiq imagine` y de video con audio estereo sincronizado mediante `cortiq animate`.
- Servidor compatible con la API de OpenAI para exponer el modelo en la red local desde la aplicacion movil.
- Ejecucion de modelos mayores que la memoria del telefono mediante `cortiq worker` en un escritorio emparejado (se cita un MoE de 34,7B a 16,3 tok/s con 2 GB libres).
- Swarm de habilidades y seleccion de especialistas en tiempo de carga dentro del mismo archivo.

## Casos de uso

- Despliegue en entornos sin Python: convertir un checkpoint de Hugging Face a `.cmf` y ejecutarlo con el binario de `cortiq`, evitando instalar PyTorch, CUDA o toolchain de C++.
- Inferencia local en Android e iOS: la aplicacion Cortiq carga el `.cmf` como libreria nativa y permite conversar con el modelo en el dispositivo.
- Servir modelos desde el movil a la red local: la aplicacion expone un endpoint compatible con la API de OpenAI para que otros dispositivos de la LAN consuman el modelo.
- Ejecucion distribuida movil-escritorio: con `cortiq worker` emparejado se ejecuta un modelo mayor que la RAM del telefono; se reporta un MoE de 34,7B a 16,3 tok/s con 2 GB libres.
- Distribucion verificable de modelos: `cortiq verify` confirma hashes por tensor y la firma Ed25519 permite comprobar la procedencia del archivo antes de cargarlo.
- Atencion de contexto extenso con memoria acotada: la opcion `--o1` convierte capas a un operador de streaming con estado de tamano fijo, adecuado para sesiones largas sin crecimiento de memoria.
- Generacion de imagen y video desde el mismo runtime: `cortiq imagine` y `cortiq animate` producen imagenes y video con audio estereo sincronizado a partir de archivos `.cmf`.
- Empaquetado de especialistas: las *masks* por tarea y los *swarm* de habilidades permiten distribuir varios especialistas en un unico archivo compartiendo backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo cita dos cifras medidas de rendimiento operativo: un MoE de 34,7B ejecutado a 16,3 tok/s mediante `cortiq worker` con 2 GB libres, y Bonsai-27B a 40 tok/s en una RTX 4090 (dato perteneciente al modelo indexado, no al repositorio de formato).

## Requisitos de hardware

- CPU universal: el runtime no requiere CUDA ni framework ML; se ejecuta en CPU en cualquier plataforma.
- GPU: via wgpu, compatible con Vulkan, DX12 y Metal; no precisa instalacion de CUDA.
- Moviles: Android e iOS mediante la aplicacion Cortiq, que integra el runtime como libreria nativa.
- Modelos publicados con sus tamanos en disco (referencia para dimensionar): Bonsai-1.7B a 0,33 GB; Bonsai-27B a 5,10 GB; Nanbeige4.2-3B a 2,36 GB; KAT-Coder-V2.5 (34,7B-A3B MoE) a 12,65 GB; Qwen3.6-27B a 14,26 GB; Qwen3.6-35B-A3B a 18,68 GB; DeepSeek-V4-Flash (1T-A32B) en partes, 455 GB.
- Opciones de despliegue: `cortiq-cli` (instalable con `cargo install cortiq-cli` o mediante binarios precompilados para seis objetivos), aplicacion movil con servidor OpenAI-compatible y `cortiq worker` para ejecucion cooperativa.
- Latencia y throughput: solo se cita el caso de ejemplo del MoE de 34,7B a 16,3 tok/s con 2 GB libres; no hay mediciones sistematicas publicadas.

## Comparativa con modelos similares

| Formato | Licencia | Requiere Python/CUDA | Autocontenido (tokenizer + plantilla) | Verificacion de integridad | Soporte multimodal en el contenedor |
|---|---|---|---|---|---|
| CMF (Cortiq) | Apache-2.0 | No; runtime Rust con CPU y wgpu | Si, en el mismo archivo | Hashes por tensor y firma Ed25519 | Imagen y video con audio |
| GGUF (llama.cpp) | MIT (runtime) | No; runtime C/C++ | Si, tokenizador y plantilla en metadatos | Disponible en versiones recientes | Imagen (proyectores separados) |
| safetensors | Apache-2.0 | Si; stack Python y framework ML | No; tokenizer y plantilla en ficheros aparte | Hashes externos | No aplica |
| ONNX | Apache-2.0 | Si; runtime ONNX Runtime | No | Checkpoint comunitario opcional | No aplica |

La comparativa se limita a caracteristicas de formato documentadas; no se dispone de datos comparativos de rendimiento entre CMF y estos formatos.

## Limitaciones y advertencias

- El repositorio `infosave/cmf` no contiene pesos; es un indice y especificacion. No debe confundirse con un modelo utilizable directamente.
- No hay informacion sobre idiomas soportados, contexto, parametros ni benchmarks de los modelos indexados en la ficha proporcionada.
- El ecosistema CMF depende de un runtime propio (`cortiq-cli`); la interoperabilidad con vLLM, TGI o llama.cpp no esta documentada.
- Los datos de rendimiento citados (16,3 tok/s para el MoE de 34,7B y 40 tok/s para Bonsai-27B) corresponden a mediciones puntuales del autor y no van acompanados de metodologia reproducible en la informacion disponible.
- La deteccion de la libreria `cortiq` y del formato es muy reciente (repositorio creado en agosto de 2026, actualizado en diciembre de 2026) y no cuenta con validacion independiente conocida.
- La licencia Apache-2.0 permite uso comercial, pero cada modelo indexado puede tener su propia licencia; deben revisarse individualmente antes de usarlos en produccion.
- La atencion de estado fijo (`--o1`) es una modificacion de comportamiento en inferencia; conviene validar la degradacion de calidad frente a la atencion softmax original en la tarea concreta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/infosave/cmf
- Especificacion: `SPEC.md` en el repositorio de Hugging Face
- Formatos y cuantizacion: `FORMATS.md` en el repositorio de Hugging Face
- Codigo fuente: https://github.com/infosave2007/cmf (Apache-2.0)
- Runtime CLI: https://crates.io/crates/cortiq-cli
- Binarios precompilados: https://github.com/infosave2007/cmf/releases/latest
- Aplicacion movil (demo): https://huggingface.co/spaces/infosave/cortiq-mobile
- Codigo de la aplicacion movil: https://github.com/infosave2007/cmfmobile (Apache-2.0)
- Aplicacion en Google Play: https://play.google.com/store/apps/details?id=ai.cortiq.cmf_mobile
- Listado de modelos publicados: https://huggingface.co/infosave
