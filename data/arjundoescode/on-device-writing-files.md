# arjundoescode/on-device-writing-files

## Resumen

`arjundoescode/on-device-writing-files` no es un modelo unico, sino un repositorio agregador de 0,4 GB que empaqueta en un solo lugar varios modelos pequenos de escritura asistida (reconocimiento automatico del habla y correccion gramatical) junto a los motores WASM que los ejecutan. El autor es `arjundoescode` y el objetivo declarado es que una aplicacion web pueda descargar todo el paquete una sola vez y ejecutar la inferencia localmente en el navegador, ademas de conservar una copia si los repositorios originales desaparecen.

El paquete reune cuatro piezas de modelos: `whistle.cact` (Cactus Compute, ASR en siete idiomas), `speedasr/` (SpeedAudio261119, ASR en ingles), `canary/` (exportacion ONNX int-8 de NVIDIA Canary 180M Flash, ASR en ingles, aleman, frances y espanol) y los ONNX cuantizados de `Unbabel/gec-t5_small` para correccion gramatical en ingles. Acompagnan a los pesos dos binarios WASM: ONNX Runtime Web 1.31.1 y Harper 3.2.0.

Su relevancia es practica: demuestra una arquitectura de distribucion "todo en uno" para IA en dispositivo (navegador o escritorio sin GPU), con licencias heterogeneas por carpeta y una unica excepcion de modificacion respecto a los originales (cuantizacion dinamica de `speedasr/`). No incorpora un LLM generativo generalista; es un conjunto de utilidades de escritura y dictado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo de modelos: ASR (Cactus/Whistle, SpeedASR, NVIDIA Canary 180M Flash en ONNX) y correccion gramatical seq2seq T5 small (gec-t5) |
| Parametros totales | No disponible (Canary 180M Flash: ~180 M segun nombre del modelo base; resto no disponible) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX int-8 (Canary, GEC-T5), QInt8 en MatMul via `quantize_dynamic` (encoder y joiner de SpeedASR); formato `.cact` sin especificar en la model card |
| Idiomas soportados | Whistle: 7 idiomas; Canary: ingles, aleman, frances y espanol; SpeedASR: ingles; GEC-T5: ingles |
| Licencia | `other` con esquema `per-folder`: Apache 2.0 (whistle, speedasr, harper), CC BY 4.0 (canary), Apache 2.0 (GEC-T5, ONNX Runtime Web via MIT en `engines/LICENSE-onnxruntime`) |
| Formato de pesos | `.cact`, `.onnx` (int-8), `.json` (tokenizer), `.txt` (vocab/tokens), `.wasm` (motores) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio: es un espejo curado con commit fijado de cuatro artefactos. `whistle.cact` corresponde a `Cactus-Compute/whistle` (revision `88cb00ee...`), un motor de reconocimiento de voz orientado a dispositivo. `speedasr/` proviene de `SpeedAudio261119/SpeedASR-v1-65M` (revision `276f8857...`), sistema ASR de tipo encoder-decoder con joiner (esquema compatible con transducer/RNN-T) de aproximadamente 65 M de parametros. `canary/` es un export ONNX de `nvidia/canary-180m-flash` producido por `istupakov`, en version int-8. La correccion gramatical la aportan `encoder_model_quantized.onnx` y `decoder_model_merged_quantized.onnx`, export ONNX int-8 de `Alfre9s/ourfamilybook-grammar`, a su vez derivado de `Unbabel/gec-t5_small`.

Las unicas modificaciones respecto a los originales son las de `speedasr/`: los pesos del encoder y del joiner se convirtieron de 32 a 8 bits con `quantize_dynamic` de ONNX Runtime (solo operaciones MatMul, QInt8) y se renombraron los ficheros; el decoder y `tokens.txt` no se tocaron. La model card proporciona hashes SHA-256 de cada artefacto, lo que permite verificar integridad. La pieza de motores son dos binarios WASM: `ort-wasm-simd-threaded.wasm` (ONNX Runtime Web 1.31.1, MIT) y `harper_wasm_slim_bg.wasm` (Harper 3.2.0 de Automattic, Apache 2.0, correccion ortografica y gramatical en ingles). No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO.

## Capacidades

- Reconocimiento automatico del habla en el navegador o en dispositivo: `whistle.cact` para siete idiomas; `speedasr/` para ingles; `canary/` para ingles, aleman, frances y espanol.
- Correccion gramatical en ingles mediante el modelo seq2seq T5 small (gec-t5) en formato ONNX int-8.
- Deteccion y sugerencia de errores ortograficos y gramaticales con Harper (WASM) sobre texto ingles.
- Ejecucion 100% local sin GPU: los motores WASM y los pesos int-8 estan disenados para inferencia en CPU (WebAssembly con SIMD y multihilo).
- Suministro de motores necesarios para lanzar los modelos: ONNX Runtime Web incluido en el propio repo.
- Integridad y reproducibilidad: hashes SHA-256 y revisiones de commit fijadas para cada fuente.
- No soporta generacion de texto generalista, tool calling, razonamiento multi-paso ni vision.

## Casos de uso

- Dictado por voz en aplicaciones web: el usuario habla y `whistle.cact` o `canary/` transcriben en el cliente; al descargar el paquete una vez, no se requieren llamadas a servidor ni conexion continua.
- Correccion gramatical en linea dentro de un editor: el par ONNX de gec-t5 puede corregir frases en ingles localmente, reenviando la salida a un area de texto sin exponer datos del usuario.
- Revisión ortografica y gramatical con Harper: se puede ejecutar el WASM de Harper directamente en el navegador para marcar y sugerir errores en textos ingleses, integrandolo en editores o formularios.
- Notas de voz transcritas en aplicaciones de accesibilidad: la combinacion de ASR en varios idiomas (whistle, canary) permite transcribir mensajes en espanol, frances, aleman e ingles sin salida de red, util para usuarios con movilidad reducida o entornos sin conectividad.
- Aplicaciones de escritura en escuelas o entornos sensibles: el modelo procesa la voz localmente, evitando enviar audio de menores a servidores externos, y el paquete descargable con hashes documenta la cadena de custodia.
- Archivo y replicacion de modelos ante desaparición de fuentes: los ficheros se mantienen con revisiones fijadas y checksums para que proyectos academicos o demos en produccion no dependan de que los repositorios originales sigan disponibles.
- Entornos sin internet (aviones, campo, buques): el dictado y la correccion son posibles en una PWA tras descargar el paquete de 0,4 GB, sin GPU y con CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- CPU: los modelos estan cuantizados a int-8 y se ejecutan en WebAssembly (SIMD + multihilo), por lo que son aptos para navegadores modernos en portatil o sobremesa sin GPU.
- VRAM: no aplica; la ejecucion esta pensada sobre CPU/memoria del navegador. El tamano total de descarga es 0,4 GB.
- GPU recomendadas: no disponibles; el paquete esta disenado para inferencia en CPU sobre WebAssembly, no para vLLM/TGI ni para servidores GPU.
- Opciones de despliegue: en navegador mediante ONNX Runtime Web 1.31.1 (WASM) y Harper 3.2.0; para `whistle.cact` no se documenta motor adicional en la model card; no se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles (no hay cifras publicadas en la informacion proporcionada).

## Comparativa con modelos similares

No disponible: el repositorio es un agregador de cuatro modelos distintos de ASR y correccion gramatical, y no incluye datos comparativos propios con alternativas de su misma categoria.

## Limitaciones y advertencias

- Licencias heterogeneas: no existe una unica licencia; cada carpeta tiene la suya (Apache 2.0, CC BY 4.0 o MIT en el caso de uno de los motores). Hay que revisar `LICENSE`, `canary/LICENSE`, `engines/LICENSE-harper` y `engines/LICENSE-onnxruntime` antes de uso comercial. El campo general de la tarjeta es `other` con nombre `per-folder`.
- Atribucion obligatoria en la pieza CC BY 4.0: `canary/` requiere citar autoria (NVIDIA, export ONNX de istupakov) y no puede tratarse como Apache 2.0.
- Sin datos linguisticos ni de entrenamiento documentados: no se conoce la composicion del corpus, sesgos por idioma ni tasa de error por dialecto.
- Riesgo de alucinacion y errores de transcripcion en ASR: los modelos pequenos de voz cometen errores en audio ruidoso, acentos no nativos y nombres propios; no hay metricas WER publicadas.
- Correccion gramatical limitada al ingles (`gec-t5_small`) y al spelling/grammar de Harper (tambien ingles); el espanol solo cubre ASR via `canary/`.
- `speedasr/` ha sido cuantizado a int-8 por el autor del repositorio: puede perder precision frente al modelo original de 32 bits.
- El paquete no incluye un LLM generativo ni tool calling; no es apto para tareas de razonamiento complejo ni agentes.
- Ficheros sin documentacion de uso en la model card: `whistle.cact` no detalla como cargarlo; el consumidor necesita el runtime de Cactus.
- Repositorio con 0 descargas y 0 likes en el momento de redactar la ficha y creado el 24 de diciembre de 2026; conviene fijar la revision del propio repo, no solo las de los modelos base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arjundoescode/on-device-writing-files
- Modelo base Cactus Compute Whistle: https://huggingface.co/Cactus-Compute/whistle
- Modelo base SpeedASR-v1-65M: https://huggingface.co/SpeedAudio261119/SpeedASR-v1-65M
- Export ONNX de Canary 180M Flash: https://huggingface.co/istupakov/canary-180m-flash-onnx
- Modelo base NVIDIA Canary 180M Flash: https://huggingface.co/nvidia/canary-180m-flash
- Export GEC-T5 que sirve de origen a los ONNX gramaticales: https://huggingface.co/Alfre9s/ourfamilybook-grammar
- Modelo base de correccion gramatical: https://huggingface.co/Unbabel/gec-t5_small
- ONNX Runtime Web en npm: https://www.npmjs.com/package/onnxruntime-web
- Harper.js en npm: https://www.npmjs.com/package/harper.js
