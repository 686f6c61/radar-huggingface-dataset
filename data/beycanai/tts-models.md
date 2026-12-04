# beycanai/tts-models

## Resumen

`beycanai/tts-models` no es un modelo único, sino un repositorio agregador de 47,3 GB que empaqueta, sin modificar, un conjunto de modelos de audio agrupados por familia funcional: síntesis de voz (text-to-speech), reconocimiento automático de habla (ASR) y alineamiento forzado, conversión de voz (RVC) y separación de fuentes. Lo mantiene el usuario beycanai con el objetivo explícito de servir como paquete de descarga directa para ComfyUI, de modo que las carpetas del repositorio coinciden con la estructura de `ComfyUI/models/`.

El interés práctico del repositorio es que reúne en un solo `hf download` pesos que de otro modo habría que recoger de una decena de repositorios distintos: cinco variantes de Qwen3-TTS (0.6B y 1.7B, en versiones Base, CustomVoice y VoiceDesign), VoxCPM2 de OpenBMB, BreezyVoice-300M de MediaTek Research con sus dependencias (G2PW y bert-base-chinese), Step-Audio-EditX de StepFun, Qwen3-ASR-1.7B, Qwen3-ForcedAligner-0.6B, whisper-large-v3, Breeze-ASR-25, la base RVC (HuBERT, RMVPE y los modelos preentrenados v2) y los separadores Mel-Band-RoFormer y htdemucs_ft.

Conviene subrayar que el autor no entrena ni modifica ningún peso: cada fichero se copia tal cual desde su origen y conserva la licencia de origen, salvo que la fila indique lo contrario. El repositorio no publica especificaciones propias de arquitectura, contexto, idiomas ni benchmarks; toda la información técnica relevante pertenece a los modelos upstream, que se resumen a continuación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agregado heterogéneo: transformers para TTS/ASR (Qwen3-TTS, Qwen3-ASR, Whisper, VoxCPM2, BreezyVoice), tokenizadores de audio neurales (Step-Audio-Tokenizer), HuBERT + RMVPE para RVC, y modelos de separación basados en transformer de banda de mel (Mel-Band-RoFormer, htdemucs_ft) |
| Parametros totales | No disponible como cifra única; por componente: Qwen3-TTS 0.6B y 1.7B, Qwen3-ASR 1.7B, Qwen3-ForcedAligner 0.6B, BreezyVoice 300M, whisper-large-v3 ~1.55B, Breeze-ASR-25 no disponible, VoxCPM2 no disponible, Step-Audio-EditX no disponible, Mel-Band-RoFormer no disponible, htdemucs_ft no disponible |
| Parametros activos | No disponible (no se documenta ningún componente MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible como conjunto; el repositorio incluye pesos en `safetensors`, `onnx`, `.pt`, `.ckpt` y `.th`, sin indicar cuantizaciones oficiales |
| Idiomas soportados | No disponible en la información del repositorio; por los modelos upstream se infiere cobertura multilingüe en Qwen3-TTS/Qwen3-ASR y Whisper, y foco en chino e inglés en BreezyVoice, Breeze-ASR-25 y G2PW |
| Licencia | `other` a nivel de repositorio; cada componente conserva su licencia (mayoritariamente Apache-2.0, con excepciones: lj1995 para `rvc_base/`, MIT según model card para Mel-Band-RoFormer, y sin licencia declarada para Step-Audio-EditX y los pesos de htdemucs_ft) |
| Formato de pesos | `safetensors`, `onnx`, `.pt` (RMVPE), `.ckpt` (Mel-Band-RoFormer), `.th` (htdemucs_ft) |

## Arquitectura y entrenamiento

El repositorio no entrena nada: es una operación de empaquetado y espejo. Cada carpeta con nombre de repositorio de Hugging Face (`Owner--Name`, o el nombre del repo) contiene los ficheros de ese repositorio con sus nombres y subcarpetas originales, y los textos de licencia y avisos se recogen en `licenses/`. La única manipulación declarada es el descomprimido de `G2PWModel-v2-onnx.zip` en su carpeta `G2PWModel`, y el renombrado del fichero de licencia de lj1995 (`使用需遵守的协议-LICENSE.txt` pasa a `licenses/lj1995_VoiceConversionWebUI_LICENSE.txt`).

Por tanto, la arquitectura real es la de cada modelo upstream: Qwen3-TTS es un sistema TTS basado en un LLM de 0.6B o 1.7B con tokenizador de audio a 12 Hz (de ahí el sufijo `12Hz` en los nombres), con variantes Base (modelo base), CustomVoice (control de timbre) y VoiceDesign (diseño de voz por descripción); Qwen3-ASR-1.7B y Qwen3-ForcedAligner-0.6B son modelos Qwen3 adaptados a reconocimiento y alineamiento; VoxCPM2 es un TTS de OpenBMB; BreezyVoice-300M es un TTS de MediaTek Research que depende de G2PW (conversión grafema-fonema para chino) y de bert-base-chinese; Step-Audio-EditX incluye su propio tokenizador de audio; whisper-large-v3 y Breeze-ASR-25 cubren ASR; RVC aporta HuBERT para extracción de características, RMVPE para estimación de F0 y los preentrenados v2 en seis variantes (f0G/f0D a 32k, 40k y 48k); y la separación de fuentes se cubre con Mel-Band-RoFormer y htdemucs_ft. No se documentan en el repositorio datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO.

## Capacidades

- Síntesis de voz (text-to-speech) mediante Qwen3-TTS en cinco variantes: 1.7B Base, 1.7B VoiceDesign, 1.7B CustomVoice, 0.6B Base y 0.6B CustomVoice.
- Síntesis de voz adicional con VoxCPM2 (OpenBMB) y BreezyVoice-300M (MediaTek Research), esta última orientada a chino con apoyo de G2PW y bert-base-chinese.
- Edición y manipulación de audio con Step-Audio-EditX, que incluye su tokenizador de audio (`Step-Audio-Tokenizer`).
- Reconocimiento automático de habla con Qwen3-ASR-1.7B, whisper-large-v3 y Breeze-ASR-25.
- Alineamiento forzado entre audio y transcripción con Qwen3-ForcedAligner-0.6B.
- Conversión de voz (voice conversion) con la base RVC: HuBERT para representaciones, RMVPE para F0 y preentrenados v2 a 32k, 40k y 48k en modos f0G y f0D.
- Separación de fuentes con Mel-Band-RoFormer y htdemucs_ft (este último, el modelo fine-tuned de cuatro stems de Demucs).
- Integración directa con ComfyUI: la estructura de carpetas replica `ComfyUI/models/`, de modo que un solo comando deja los pesos en su sitio.
- Tool calling, agentes, visión, audio de entrada en LLM, thinking mode y otras capacidades de propósito general: no disponibles en este repositorio, que es exclusivamente de audio.

## Casos de uso

- Doblaje y locución automatizada en ComfyUI: descargar el repositorio en `ComfyUI/models` y usar Qwen3-TTS-12Hz-1.7B-CustomVoice para generar voces con timbre controlado dentro de un grafo de nodos, sin gestionar descargas individuales por modelo.
- Diseño de voces para prototipos de producto: la variante VoiceDesign de Qwen3-TTS permite describir la voz deseada y generar muestras; útil para validar tono y estilo antes de invertir en grabación profesional.
- Subtitulado y transcripción de archivos largos: Qwen3-ASR-1.7B o whisper-large-v3 generan transcripciones, y Qwen3-ForcedAligner-0.6B las alinea a nivel de palabra para producir subtítulos con marcas de tiempo precisas.
- Transcripción de contenido en chino: Breeze-ASR-25 y BreezyVoice-300M, junto con G2PW y bert-base-chinese, cubren el pipeline completo de ASR y TTS para mandarín dentro del mismo paquete.
- Producción musical y postproducción: Mel-Band-RoFormer y htdemucs_ft separan voces, batería, bajo y otros stems de una mezcla, lo que permite remezclar, extraer acapellas o crear instrumentales.
- Conversión de voz para proyectos de accesibilidad o entretenimiento: la base RVC (HuBERT + RMVPE + preentrenados v2) permite entrenar y aplicar un modelo de conversión de voz sobre una grabación propia.
- Edición de audio por instrucciones: Step-Audio-EditX y su tokenizador permiten manipular atributos del habla (estilo, emoción, contenido) en flujos de edición, aunque su licencia no está declarada upstream y requiere revisión legal antes de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas propias (MOS, WER, CER, SDR) ni comparativas; cualquier cifra de rendimiento habría que consultarla en las model cards de cada modelo upstream.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada. Como referencia de orden de magnitud, los componentes de 0.6B en `safetensors` ocupan del orden de 1,2 GB en fp16 y los de 1.7B del orden de 3,4 GB en fp16, antes de overhead de activaciones y del tokenizador de audio; whisper-large-v3 ronda 3 GB en fp16. Son estimaciones de tamaño de pesos, no medidas del repositorio.
- GPU recomendadas: no disponibles en la información del repositorio. Por tamaño de pesos, los componentes de 0.6B y 1.7B son aptos para GPU de consumo con 8-16 GB de VRAM; whisper-large-v3 y los modelos de separación requieren comprobar sus requisitos upstream.
- Cabe en GPU de consumo: previsiblemente sí para Qwen3-TTS 0.6B/1.7B, Qwen3-ASR-1.7B, Qwen3-ForcedAligner-0.6B y BreezyVoice-300M; para el resto, no disponible.
- Opciones de despliegue: el repositorio está pensado para ComfyUI (`hf download beycanai/tts-models --local-dir ComfyUI/models`). Para inferencia fuera de ComfyUI, cada componente se sirve con las herramientas de su upstream (no especificadas en el repositorio); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

El repositorio no es comparable como modelo único; la comparación relevante es entre los componentes incluidos y sus alternativas de la misma categoría.

| Categoría | Componente incluido | Alternativa típica | Licencia | Disponibilidad |
|---|---|---|---|---|
| TTS multilingüe | Qwen3-TTS-12Hz-1.7B (Base/CustomVoice/VoiceDesign) | VoxCPM2 (también incluido), BreezyVoice-300M (también incluido) | Apache-2.0 | Hugging Face, vía este repo o el upstream |
| TTS en chino | BreezyVoice-300M + G2PW + bert-base-chinese | Qwen3-TTS (multilingüe) | Apache-2.0 | Hugging Face |
| ASR multilingüe | whisper-large-v3, Qwen3-ASR-1.7B | Breeze-ASR-25 (foco chino/inglés) | Apache-2.0 | Hugging Face |
| Alineamiento forzado | Qwen3-ForcedAligner-0.6B | no disponible en el repositorio | Apache-2.0 | Hugging Face |
| Conversión de voz | RVC base (HuBERT + RMVPE + preentrenados v2) | no disponible en el repositorio | lj1995 (solo investigación) | Hugging Face |
| Separación de fuentes | Mel-Band-RoFormer, htdemucs_ft | no disponible en el repositorio | MIT según model card / sin declarar | Hugging Face |

## Limitaciones y advertencias

- El repositorio no es un modelo: no tiene model card técnica propia, ni benchmarks, ni especificaciones de contexto o idiomas. Cualquier evaluación debe hacerse sobre el modelo upstream correspondiente.
- Licencia agregada `other`: la licencia real depende de cada componente y varias filas tienen restricciones serias. `rvc_base/` está bajo la licencia lj1995, que es MIT con una cláusula añadida en chino que restringe el uso a investigación y responsabiliza al usuario de las voces que exporte; quien no acepte la cláusula no puede usar ni citar el paquete.
- Step-Audio-EditX y los pesos de htdemucs_ft no declaran licencia upstream; el repositorio no añade ni reclama ninguna. No deben usarse en producción comercial sin aclarar la titularidad.
- Mel-Band-RoFormer figura como MIT según su model card, pero el upstream no incluye texto de licencia.
- Riesgo de alucinación y sesgos: no evaluados en el repositorio. En TTS se traduce en prosodia o pronunciación incorrectas; en ASR, en transcripciones inventadas ante audio ruidoso o silencios; en separación, en artefactos y sangrado entre stems.
- Idiomas: no declarados a nivel de repositorio; la cobertura multilingüe depende de cada componente y BreezyVoice, Breeze-ASR-25 y G2PW están centrados en chino.
- Tamaño de descarga: 47,3 GB en total, sin descarga selectiva documentada más allá de las rutas por carpeta; conviene planificar el espacio en disco antes de ejecutar el comando.
- Los pesos se copian sin verificación de integridad publicada (hashes, firmas); para producción conviene contrastar con los repositorios upstream.
- Fechas del repositorio (creado 2026-11-29, actualizado 2026-12-03) y cero descargas y likes: no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beycanai/tts-models
- Qwen3-TTS 1.7B Base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Qwen3-TTS 1.7B VoiceDesign: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Qwen3-TTS 1.7B CustomVoice: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Qwen3-TTS 0.6B Base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Qwen3-TTS 0.6B CustomVoice: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- BreezyVoice: https://huggingface.co/MediaTek-Research/BreezyVoice
- G2PW: https://huggingface.co/YC-Chen/g2pW
- bert-base-chinese: https://huggingface.co/google-bert/bert-base-chinese
- Step-Audio-EditX: https://huggingface.co/stepfun-ai/Step-Audio-EditX
- Step-Audio-Tokenizer: https://huggingface.co/stepfun-ai/Step-Audio-Tokenizer
- Qwen3-ASR-1.7B-hf: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Qwen3-ForcedAligner-0.6B-hf: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B-hf
- whisper-large-v3: https://huggingface.co/openai/whisper-large-v3
- Breeze-ASR-25: https://huggingface.co/MediaTek-Research/Breeze-ASR-25
- VoiceConversionWebUI (RVC, lj1995): https://huggingface.co/lj1995/VoiceConversionWebUI
- Mel-Band-RoFormer: https://huggingface.co/KimberleyJSN/melbandroformer
- Demucs (adefossez): https://github.com/adefossez/demucs
- Pesos htdemucs_ft (Meta): https://dl.fbaipublicfiles.com/demucs/hybrid_transformer/
