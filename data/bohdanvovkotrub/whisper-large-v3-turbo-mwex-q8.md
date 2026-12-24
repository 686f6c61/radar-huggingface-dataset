# bohdanvovkotrub/whisper-large-v3-turbo-mwex-q8

## Resumen

`bohdanvovkotrub/whisper-large-v3-turbo-mwex-q8` es una redistribucion del modelo de reconocimiento automatico del habla `openai/whisper-large-v3-turbo` (809 millones de parametros) empaquetada en formato compatible con MWEX, un motor de inferencia en navegador basado en WebGPU y WGSL sin dependencia de ONNX. La publica el desarrollador Bohdan Vovkotrub y esta pensada para ejecutar transcripcion de voz directamente en el cliente, sin servidores intermedios.

El paquete contiene los pesos cuantizados a `Q8_0` con alineacion de 256 bytes en formato estructura-de-arrays (SoA), junto con un manifiesto de tensores, el vocabulario BPE multilingue de 51.866 piezas y los ficheros binarios del encoder y el decoder. Esta orientado a aplicaciones como BoScriber, un transcriptor en navegador, y reduce la barrera de despliegue de un modelo de casi 800 millones de parametros a un simple `import` de JavaScript.

Su relevancia radica en que demuestra un patron de inferencia local en WebGPU con carga perezosa por rangos HTTP hacia OPFS, algo poco comun para Whisper en el navegador. La licencia es MIT y el modelo base es de OpenAI, con soporte declarado para ucraniano e ingles dentro del conjunto multilingue de Whisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large-v3 Turbo), pesos en formato SoA `Q8_0` para WebGPU/WGSL |
| Parametros totales | 809 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (Whisper); no disponible el detalle de tokens |
| Tipos de cuantizacion | `Q8_0` (8 bits, bloques con escala), alineacion de 256 bytes |
| Idiomas soportados | Multilingue, con enfasis declarado en ucraniano (`uk`) e ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `static.wgpu.bin` (~189 MiB) y `encoder_layers.wgpu.bin` (~638 MiB), mas `manifest.json` y `vocab_pieces.json` |
| Vocabulario | 51.866 piezas (BPE multilingue de Whisper) |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `openai/whisper-large-v3-turbo`, un encoder-decoder de tipo transformer disenado para reconocimiento automatico del habla. El encoder tiene 32 capas y el decoder 4 capas, lo que explica el recorte de parametros respecto a `large-v3` (unos 809 millones frente a aproximadamente 1.550 millones) y el menor coste de decodificacion. El repositorio distribuye el encoder en un fichero de unos 638 MiB y el decoder, junto con el stem convolucional Conv1/Conv2, los filtros mel y los embeddings, en otro de unos 189 MiB.

La innovacion del paquete no esta en el modelo, sino en su empaquetado: los pesos se reorganizan en estructura-de-arrays alineada a 256 bytes y cuantizados a `Q8_0`, de modo que el motor MWEX puede cargar el encoder capa por capa mediante peticiones HTTP `Range` y almacenarlo en OPFS. El vocabulario se expone como JSON de 51.866 piezas. No se documenta en la informacion disponible el proceso de entrenamiento del modelo base, ni datos sobre RLHF, DPO o composicion del dataset.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue mediante el pipeline `automatic-speech-recognition`.
- Transcripcion de audio en ucraniano e ingles, con la cobertura multilingue heredada de Whisper.
- Ejecucion local en navegador sobre WebGPU mediante el motor MWEX (shaders WGSL, sin ONNX).
- Carga perezosa por capas del encoder para reducir el pico de memoria y el tiempo de arranque.
- Integracion programatica en JavaScript mediante `createMwexClient` con una `baseUrl` apuntando al repositorio.
- No se documentan en la informacion disponible capacidades de traduccion, diarizacion, marcas de tiempo a nivel de palabra, tool calling ni modo de razonamiento.

## Casos de uso

- Transcripcion en navegador de notas de voz: el modelo se carga desde el repositorio y procesa segmentos de 30 segundos en el cliente, evitando enviar audio a un servidor.
- Aplicaciones de accesibilidad para subtitulado en directo: WebGPU permite ejecutar el encoder localmente en equipos con GPU integrada o dedicada, sin backend propio.
- Procesado de audio sensible en entornos privados: al ejecutarse en el navegador del usuario, el audio no sale del dispositivo, lo que es adecuado para grabaciones confidenciales.
- Transcripcion de contenido audiovisual para archivo y busqueda: el vocabulario BPE de 51.866 piezas cubre transcripciones multilingues de podcasts o videos para indexarlas despues.
- Integracion en herramientas de notas colaborativas como BoScriber: el modelo se consume desde JavaScript con MWEX y se puede distribuir como una dependencia web.
- Prototipos de investigacion sobre ASR en el cliente: permite comparar cuantizacion `Q8_0` frente a otras variantes y medir costes de carga por rangos HTTP sin infraestructura de servidor.
- Educacion y demos interactivas: el despliegue se reduce a una llamada `createMwexClient` con la URL del repositorio, lo que facilita talleres sobre inferencia web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Motor: WebGPU con shaders WGSL; requiere navegador compatible con WebGPU (la informacion disponible no especifica versiones minimas).
- Memoria: el repositorio ocupa 0,9 GB; el encoder se distribuye en 638 MiB y el resto en 189 MiB, con carga capa por capa hacia OPFS.
- Almacenamiento: OPFS o almacenamiento del navegador con capacidad suficiente para cachear el encoder.
- GPU: no se especifican modelos recomendados (A100, H100, RTX 4090 ni integradas); al tratarse de un motor WebGPU, el criterio es soporte de WebGPU y memoria de video disponible.
- Despliegue: el motor previsto es MWEX; no se documentan rutas con vLLM, llama.cpp, Ollama o TGI para este paquete concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bohdanvovkotrub/whisper-large-v3-turbo-mwex-q8` | 809 M | Audio de 30 s por segmento | `Q8_0` SoA | MIT | Repositorio HF (0 descargas, 1 like) |
| `openai/whisper-large-v3-turbo` | 809 M | Audio de 30 s por segmento | Pesos originales | MIT | Modelo base en HF |
| `openai/whisper-large-v3` | ~1.550 M | Audio de 30 s por segmento | No disponible | MIT | Modelo base en HF |

Las alternativas con cuantizacion especifica para otros motores (por ejemplo, formatos GGUF para llama.cpp) no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Repositorio de reciente creacion (15 de diciembre de 2026) con cero descargas y un solo "like": no hay evidencia de uso en produccion ni validaciones independientes.
- Es un empaquetado para un motor concreto (MWEX): fuera de ese ecosistema los ficheros `.wgpu.bin` no son directamente utilizables.
- La capa de inferencia depende de WebGPU, con soporte variable segun navegador y GPU; no se indican requisitos minimos.
- El paquete no documenta metricas de calidad tras la cuantizacion `Q8_0`, ni comparacion con el modelo base en castellano u otros idiomas distintos del ucraniano y el ingles.
- Whisper puede alucinar texto en segmentos de silencio o audio ruidoso; no se indica si el empaquetado incorpora mecanismos de mitigacion.
- La licencia MIT del paquete no debe confundirse con las condiciones del modelo base; conviene revisar el repositorio de OpenAI para uso comercial.
- El modelo no esta orientado a tareas fuera de ASR y no se documentan soporte de marcas de tiempo, diarizacion ni agentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bohdanvovkotrub/whisper-large-v3-turbo-mwex-q8
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Motor MWEX: https://github.com/BohdanVovkotrub/mwex
- Aplicacion BoScriber: https://github.com/BohdanVovkotrub/boscriber
