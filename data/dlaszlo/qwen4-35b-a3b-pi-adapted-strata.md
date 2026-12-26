# dlaszlo/Qwen4-35B-A3B-pi-adapted-Strata

## Resumen

Qwen4-35B-A3B-pi-adapted-Strata es un empaquetado comunitario publicado por el usuario dlaszlo que prepara los pesos Q4_K_XL adaptados con Pi de un modelo Qwen4 de 35B totales y 3B activos (MoE) para el runtime Strata. No es un fine-tuning nuevo: segun la model card, no se realizo ningun entrenamiento adicional, sino una conversion que agrupa el trunk GGUF, una tabla de embeddings por capa (PLE), el pack de runtime Strata, pesos de prediccion multi-token (MTP), dos opciones de decodificacion especulativa y un proyector de imagen en BF16.

Por la nomenclatura del modelo base (Qwen4-35B-A3B), se trata de una arquitectura Mixture of Experts con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos, con una configuracion de contexto maxima indicada en la model card de 262.144 tokens mediante el flag `--max-context`. Los metadatos del Hub informan de 20.480.458.752 parametros en los pesos completos y un tamano de repositorio de 40,9 GB.

Su relevancia es de nicho: esta destinado a usuarios del fork Strata (con motor experimental Qwen4 y build `q4_lite`) que quieran decodificacion especulativa y capacidad de vision separada. Para llama.cpp, la propia model card remite al GGUF original de netprojects.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE); 40 capas principales, 1.021 tensores en el trunk (pipeline: no disponible) |
| Parametros totales | 35B nominales (nombre del modelo); metadatos del Hub: 20.480.458.752 |
| Parametros activos | 3B nominales (segmento A3B del nombre); cifra exacta no disponible |
| Longitud de contexto | Hasta 262.144 tokens (`--max-context`) |
| Tipos de cuantizacion | Q4_K_XL (pesos principales), Q5_0 (tabla PLE), BF16 (proyector de imagen); incluido un pack DF2P (dflash2-mix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`trunk40.gguf`, `ple-Q5_0.gguf`, `mtp-rt/`), pack propietario Strata (`pack/`), `dflash2-mix.pack`, `mmproj-Qwen4-35B-A3B-BF16.gguf` |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B en su variante Pi-adapted, un MoE de 40 capas principales. Esta conversion no entrena pesos: empaqueta la cuantizacion Q4_K_XL Q4_K_XL en un trunk GGUF (`trunk40.gguf`), anade una tabla de embeddings por capa separada en `ple-Q5_0.gguf` (per-layer embeddings) y distribuye datos densos, registros de conversion y desplazamientos de bytes dentro de un directorio `pack/` que debe mantenerse siempre junto al trunk, porque el indice de expertos usa offset sobre ese archivo concreto.

Sobre ese trunk se superponen dos mecanismos de aceleracion de inferencia. Por un lado, `mtp-rt/` contiene pesos de prediccion multi-token (MTP) de tipo draft integrado; por otro, `dflash2-mix.pack` es un drafter externo de decodificacion especulativa empaquetado a partir de la publicacion Mix de BlackwellBoy, con familia `qwen4` y tap `block-input`. La model card advierte de que solo debe seleccionarse un modo de drafting a la vez. La vision se resuelve fuera del trunk, con un lector de imagenes separado que consume `trunk40.gguf` y `mmproj-Qwen4-35B-A3B-BF16.gguf`. No hay datos publicados sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en contexto largo: la configuracion de Strata admite hasta 262.144 tokens de ventana.
- Codigo y matematicas: no hay evaluaciones publicadas especificas para esta conversion, pero al derivar de Qwen4-35B-A3B hereda las capacidades del modelo base (no verificadas en esta ficha).
- Prediccion multi-token (MTP) integrada mediante `mtp-rt/`, orientada a reducir latencia de decodificacion.
- Decodificacion especulativa externa opcional con el pack DFlash2 Mix (`dflash2-mix.pack`), seleccionable como alternativa al MTP.
- Vision por imagen: soportada a traves del proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` y el lector de imagenes de Strata.
- Ejecucion cuantizada ligera: build `q4_lite` de Strata con pesos Q4_K_XL y PLE en Q5_0.
- Tool calling, agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Cobertura multilingue: no disponible (idiomas no declarados en el Hub).

## Casos de uso

- Generacion de texto de contexto muy largo en local: con `--max-context 262144`, el modelo permite procesar documentos completos, codigo de repositorios monolito o transcripciones extensas en una sola pasada, algo que justifica el uso de un MoE de solo 3B activos frente a un denso de 35B.
- Inferencia acelerada por especulacion: en Strata con `dflash2-mix.pack` o con MTP se puede reducir la latencia por token en generacion interactiva, siempre que se elija un unico modo de drafting para evitar conflictos.
- Analisis de imagenes y documentos mixtos: el lector de imagenes separado con proyector BF16 permite alimentar capturas, diagramas o paginas escaneadas junto con texto, en aplicaciones de extraccion o resumen.
- Despliegue en estaciones de trabajo con una unica GPU de gama alta: con Q4_K_XL y PLE en Q5_0, el consumo de VRAM es notablemente inferior al de un modelo denso de 35B en 8 bits, adecuado para entornos de investigacion sin cluster.
- Prototipado de pipelines de decodificacion especulativa: el repositorio documenta hashes SHA-256 y trazabilidad de pesos (fuente GGUF y Mix drafter), lo que lo convierte en un banco de pruebas reproducible para validar estrategias de drafting.
- Evaluacion comparativa de cuantizaciones: la separacion entre trunk, PLE, pack y proyectores permite medir de forma aislada el impacto de cada componente en calidad y velocidad dentro del motor Qwen4 experimental.
- Reproducibilidad de entornos: la inclusión de `SHA256SUMS` y la advertencia de no separar `pack/` del trunk facilita configuraciones congeladas para experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no publicada; el repositorio completo ocupa 40,9 GB en disco. Con pesos Q4_K_XL y PLE en Q5_0, la huella de inferencia debe ser muy inferior a 40,9 GB (el pack incluye datos auxiliares y conversiones), pero la cifra concreta depende de los ajustes de runtime y no esta documentada.
- GPU recomendadas: no especificadas en la model card. Para un MoE de 35B totales y 3B activos en Q4 duro, es razonable esperar GPU de gama alta (RTX 4090, A100, H100) o configuraciones equivalentes, aunque esto no es un dato confirmado del autor.
- Cabeza en GPU de consumo: no confirmado; la combinacion de licencia y estado del proyecto sugiere que se prueba en equipos de usuario, pero falta tabla oficial.
- Opciones de despliegue: exclusivamente el fork Strata (https://github.com/dlaszlo/strata) con motor Qwen4 experimental y build `q4_lite`. Para llama.cpp hay que usar el GGUF original de netprojects, no este repositorio.
- Latencia y throughput: no disponibles. La decodificacion especulativa (MTP o DFlash2 Mix) esta pensada para reducir latencia, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted-Strata (este) | 35B nominales (20,48B en metadatos), ~3B activos | 262.144 tokens (config Strata) | Sin benchmarks publicados | Apache 2.0 | Hugging Face, solo runtime Strata |
| netprojects/Qwen4-35B-A3B-pi-adapted-GGUF | Mismo backbone, empaquetado GGUF unico | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF compatible con llama.cpp |
| BlackwellBoy/Qwen4-35B-A3B-Mix-DFlash2 | Backbone Qwen4-35B-A3B + drafter DF2 | No disponible | Sin benchmarks publicados | No disponible | Drafter externo reutilizado por este pack |
| Qwen3-30B-A3B (referencia de la misma familia, version previa) | 30B totales, ~3B activos | 262.144 tokens en la version Qwen3 | Ampliamente publicado en su lanzamiento | Apache 2.0 | Formatos GGUF y safetensors estandar, vLLM, llama.cpp |

## Limitaciones y advertencias

- Acoplamiento al runtime: los pesos no funcionan en llama.cpp ni en vLLM; solo en el fork Strata con motor Qwen4 experimental. El autor remite explicitamente al GGUF original para llama.cpp.
- Integridad del pack: `pack/` contiene desplazamientos de bytes que indexan `trunk40.gguf`; separarlos rompe el modelo.
- Modos de drafting excluyentes: MTP y DFlash2 Mix no pueden activarse simultaneamente, segun la model card.
- Cero traccion comunitaria: 0 descargas y 0 likes a fecha de creacion (26 de diciembre de 2026), sin pipeline informado ni idiomas declarados; no hay validacion independiente.
- Trazabilidad con discrepancias: el nombre del modelo indica 35B, los metadatos del Hub indican 20.480.458.752 parametros y el trunk describe 40 capas y 1.021 tensores. Es necesario verificar la arquitectura real contra la fuente original.
- Sin datos de entrenamiento ni evaluacion: no se informa de dataset, tokens, RLHF/DPO ni benchmarks; cualquier afirmacion de calidad debe verificarse con pruebas propias.
- Riesgo de alucinacion y sesgos: inherentes a cualquier LLM, pero sin estudios publicados para esta variante cuantizada; la conversion a Q4_K_XL y PLE en Q5_0 puede degradar la fidelidad de capas, especialmente en tareas de razonamiento numerico.
- Licencia: Apache 2.0 en el Hub, pero conviene revisar el archivo NOTICE del autor, adjunto solo como referencia en la model card.
- Uso en produccion: no recomendado sin evaluacion propia; el proyecto depende de un fork experimental mantenido por un unico autor.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/dlaszlo/Qwen4-35B-A3B-pi-adapted-Strata
- Modelo base GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Revision concreta del GGUF fuente: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF/tree/598585f1ad941e533b17232e47d228a14cb92a7b
- Drafter Mix DFlash2: https://huggingface.co/BlackwellBoy/Qwen4-35B-A3B-Mix-DFlash2/tree/0ca5ccef413f7f54aa7fd8826435f47b4990c2d1
- Fork Strata: https://github.com/dlaszlo/strata
- Guia de perfil de servidor Qwen4 en Strata: https://dlaszlo.github.io/localllm/setup/server/qwen4/
- NOTICE de atribucion y cambios: archivo `NOTICE` dentro del repositorio de Hugging Face
