# mickael-palma/mila-helpers

## Resumen

Mila helpers es un repositorio de artefactos precompilados (programas auxiliares y modelos Core ML) para Mila, una aplicación de partituras para macOS. No se trata de un modelo de lenguaje generativo, sino de un paquete de utilidades de audio musical que la aplicación instala desde Ajustes → Helpers sin requerir Xcode, Swift ni Python. Todo el cómputo se ejecuta sobre Core ML y Accelerate, por lo que el requisito de plataforma es Apple Silicon con macOS 15 o posterior.

El repositorio agrupa redes neuronales de terceros reconvertidas a Core ML: transcripción de piano (Transkun 2.0), detección de pulsos (Beat This `final0`), separación de pistas (dettato y dettato-drums), reconocimiento de letras cantadas (w2v-bert 2.0 CTC) y separación de fuentes (htdemucs y el modelo de bajo de htdemucs_ft). Además publica plantillas sin pesos para modelos cuya licencia no permite redistribución (BS-RoFormer-SW, los expertos BS-RoFormer y GAME 1.0 large), que se rellenan en la máquina del usuario descargando el checkpoint original.

Su relevancia es práctica: empaqueta un pipeline de análisis musical completo en formato Core ML listo para producción de escritorio, con verificación de integridad vía SHA-256 en `manifest.json`. El repositorio ocupa 2,8 GB y fue construido a partir del commit `4794bb4b` de Mila. No hay información sobre parámetros, contexto ni idiomas porque no es un modelo de lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conjunto heterogéneo de redes de audio (transcripción, beat tracking, separación de fuentes, CTC) convertidas a Core ML |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de audio; ventanas de análisis definidas por cada red) |
| Tipos de cuantización | no disponible (pesos Core ML; se publican safetensors en `models/piano-listener/`) |
| Idiomas soportados | no disponible (el módulo de letras es CTC sobre w2v-bert 2.0; idiomas no declarados) |
| Licencia | mixta (`license: other`, `license_name: mixed`): MIT, Apache-2.0, GPL-3.0, CC BY-NC-SA 4.0 y componentes propietarios de Mila según archivo |
| Formato de pesos | Core ML (`.mlmodel`/`.mlpackage`), safetensors (piano-listener), plantillas sin pesos en `templates/` |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: redistribuye y convierte redes publicadas por terceros. Cada componente conserva su arquitectura original: Transkun 2.0 emplea semi-CRF neuronales a nivel de evento para transcripción de piano (Yan y Duan, NeurIPS 2021); Beat This es un modelo de beat tracking de CPJKU; dettato y dettato-drums cubren separación de pistas de banda; w2v-bert 2.0 con cabeza CTC se usa para letras cantadas; y htdemucs (Hybrid Transformer Demucs, Meta) para separación de fuentes. La conversión a Core ML la realiza el `coreml.py` de cada helper mediante el constructor MIL de coremltools, a partir de los pesos publicados sin alterar su valor.

Los modelos con licencia incompatible con la redistribución no incluyen pesos: solo se publica la red con el fichero de pesos vacío y una receta que indica qué tensor del autor va en cada posición. Los helpers `mila-stems --prepare` y `mila-voice --prepare` descargan el checkpoint original desde su fuente fijada, verifican su SHA-256 y rellenan la plantilla en el Mac del usuario. El autor afirma que cada plantilla se comprobó para no contener ningún número de los autores (se genera igual a partir de otros números). No se dispone de datos sobre volúmenes de entrenamiento, composición de datasets ni uso de RLHF/DPO, ya que corresponden a los trabajos originales y no se detallan aquí.

## Capacidades

- Separación de pistas (stems): BS-RoFormer-SW y sus expertos Finest (Leap Xe, MVSep Mega-53 drums, anvuew FT1) mediante plantillas rellenadas en local.
- Separación de fuentes: htdemucs y el modelo de bajo de htdemucs_ft sobre Core ML.
- Transcripción de piano: Transkun 2.0, con red Core ML y pesos safetensors para ventanas de análisis y bandas mel.
- Beat tracking: Beat This `final0` para detección de pulsos.
- Separación de banda: dettato y dettato-drums.
- Reconocimiento de letras cantadas: w2v-bert 2.0 music lyrics CTC con vocabulario incluido.
- Conversión de voz a canto: GAME 1.0 large (OpenVPI) mediante plantilla rellenada desde la release de GitHub.
- Verificación de integridad: cada archivo se comprueba contra el SHA-256 de `manifest.json`, cuyo propio hash lleva la aplicación.
- No incluye generación de texto, tool calling, agentes ni capacidades multimodales fuera del audio.

## Casos de uso

- Transcripción de piano a partitura: la app usa Transkun 2.0 para convertir interpretaciones grabadas en eventos de nota con tiempos, adecuado por su enfoque event-based con semi-CRF que evita el paso frame-level.
- Separación de stems para producción musical: htdemucs y los expertos BS-RoFormer permiten aislar voces, batería, bajo y otros instrumentos en el Mac del usuario sin subir audio a la nube.
- Extracción de la línea de bajo: el modelo de bajo de htdemucs_ft se emplea para obtener una pista de bajo limpia destinada a transcripción o remezcla.
- Detección de tempo y pulsos: Beat This `final0` proporciona la rejilla rítmica necesaria para alinear partituras, cuantizar MIDI o sincronizar letras.
- Letras sincronizadas: el CTC de w2v-bert 2.0 sobre audio cantado permite transcribir la letra y alinearla con la partitura o la pista.
- Conversión de voz a canto: GAME 1.0 large, rellenado localmente desde la release de OpenVPI, permite generar una interpretación cantada a partir de una voz y una melodía.
- Instalación sin toolchain: el flujo de Ajustes → Helpers descarga artefactos verificados y evita al usuario instalar Xcode, Swift o Python, útil para distribución a músicos no técnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas (SDR, F1 de transcripción, accuracy de beat) ni comparaciones numéricas con alternativas.

## Requisitos de hardware

- Plataforma obligatoria: Apple Silicon con macOS 15 o posterior; los helpers usan únicamente frameworks de Apple (Core ML y Accelerate), sin código de terceros compilado.
- VRAM: no disponible; al ejecutarse en Core ML sobre memoria unificada, el consumo depende del modelo (los artefactos van de 36 MB a 1172 MB, más los pesos rellenados en local para las plantillas).
- GPU recomendadas: cualquier chip Apple Silicon (M1 o posterior); no se soportan GPUs NVIDIA ni AMD en este formato.
- Cabe en equipos de consumo: sí, por diseño (portátiles y sobremesas Mac con memoria unificada).
- Despliegue: exclusivamente mediante los helpers de Mila y Core ML; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a estos modelos de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|
| Mila helpers (este repo) | Paquete de helpers de audio musical para macOS | Mixta (MIT, Apache-2.0, GPL-3.0, CC BY-NC-SA 4.0, propietaria) | Core ML, safetensors, plantillas | Hugging Face, 455 descargas |
| Demucs / htdemucs (Meta) | Separación de fuentes | MIT | PyTorch | GitHub y pesos originales |
| Transkun 2.0 (Yujia Yan) | Transcripción de piano | MIT | PyTorch | GitHub y pesos originales |
| GAME 1.0 (OpenVPI) | Conversión voz a canto | CC BY-NC-SA 4.0 | Pesos en release de GitHub | GitHub |

La diferencia principal frente a los originales es el empaquetado Core ML con verificación SHA-256 y la integración en una app de escritorio; los modelos subyacentes son los mismos. No se dispone de comparaciones de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-step; cualquier uso en esos términos es inadecuado.
- Licencia mixta y restrictiva: componentes propietarios de Mila ("all rights reserved; free to use with Mila"), GPL-3.0 (anvuew FT1), CC BY-NC-SA 4.0 (GAME 1.0, prohíbe uso comercial) y modelos sin licencia declarada (BS-RoFormer-SW y dos expertos). El uso comercial requiere revisión caso por caso.
- Dependencia de fuentes externas: las plantillas requieren descargar checkpoints de Hugging Face o GitHub; si esas fuentes cambian o desaparecen, el rellenado falla (mitigado por SHA-256 fijado).
- Exclusivo de Apple Silicon y macOS 15+: no hay soporte para otras plataformas ni GPUs.
- Idiomas del módulo de letras no declarados; la calidad en castellano no está documentada.
- Riesgo de errores de transcripción, separación y alineación inherente a cada red; no se publican métricas de precisión.
- Repositorio de 2,8 GB; el espacio en disco y la memoria unificada necesarios crecen al rellenar plantillas en local.
- Sin información sobre sesgos, aunque al operar sobre audio musical el riesgo de sesgo lingüístico o cultural en datasets de entrenamiento originales no puede descartarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mickael-palma/mila-helpers
- Licencia (README del repo): https://huggingface.co/mickael-palma/mila-helpers/blob/main/README.md
- Transkun (Yujia Yan): https://github.com/Yujia-Yan/Transkun
- Demucs (Meta): https://github.com/facebookresearch/demucs
- GAME (OpenVPI): release v1.0.0 en GitHub `openvpi/GAME`
- Beat This `final0`: `safe-models/beat-this-final0` (referenciado en la model card)
- dettato / dettato-drums: `kobimusic/dettato`, `kobimusic/dettato-drums`
- w2v-bert 2.0 music lyrics CTC: `mrfakename/w2v-bert-2.0-music-lyrics-ctc`
- htdemucs en MLX: `iky1e/demucs-mlx`
- BS-RoFormer-SW: `lumabeat/bs-roformer-sw`; expertos: `pcunwa/BS-Roformer-Leap`, `noblebarkrr/BS-Roformer-MVSep-Mega-53-stems`, `anvuew/BS-RoFormer`
