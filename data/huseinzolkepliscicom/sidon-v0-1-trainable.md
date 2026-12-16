# huseinzolkepliscicom/sidon-v0.1-trainable

## Resumen

sidon-v0.1-trainable es una conversion no oficial de sidon-v0.1, un modelo de restauracion y mejora de voz desarrollado por Wataru Nakata y Yuki Saito (repositorio original alojado en la organizacion sarulab-speech). El modelo combina un extractor de caracteristicas basado en w2v-BERT 2.0 de Facebook reducido a 8 capas, con un adaptador LoRA fusionado (r=64, alpha 16) y un decodificador DAC (Descript Audio Codec) de 1536 canales que produce audio a 48 kHz. El objetivo es recuperar voz degradada (ruido, reverberacion, perdidas de paquetes) a partir de audio de telefonia o grabaciones de baja calidad.

La relevancia de este repositorio concreto radica en que la publicacion original de sidon-v0.1 se distribuyo como TorchScript congelado, en el que todos los pesos se habian convertido en constantes del grafo y no podian reentrenarse ni ajustarse (`state_dict()` vacio). Este repositorio recupera esos pesos a modulos PyTorch estandar cargables con `load_state_dict`, lo que permite fine-tuning sobre dominios especificos.

El repositorio ocupa 1.8 GB y se distribuye bajo licencia MIT. El autor de la conversion es huseinzolkepliscicom y no aporta entrenamiento nuevo: unicamente cambia el formato de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: extractor w2v-BERT 2.0 (8 capas) + LoRA PEFT (r=64, alpha 16) + decodificador DAC (Descript Audio Codec) |
| Parametros totales | 52.4M en el decodificador; el total del conjunto no esta indicado explicitamente |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; procesa tramas a 50 fps sobre audio de 16 kHz) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de restauracion de voz independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors (`decoder.safetensors`, `feature_extractor_lora.safetensors`, y subcarpeta `feature_extractor/` en formato transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura definida en el script de exportacion de los autores originales: un `Wav2Vec2BertModel` de w2v-BERT 2.0 recortado a 8 capas, con un LoRA PEFT de rango 64 y alpha 16 aplicado sobre cada `output_dense` con `bias="lora_only"`. La salida del extractor tiene 1024 canales a 50 tramas por segundo y se pasa al decodificador DAC (`dac.model.dac.Decoder(input_channel=1024, channels=1536, rates=[8, 5, 4, 3, 2])`), que genera audio a 48 kHz en forma de weight-norm (`weight_g` / `weight_v`). El decodificador tiene 52.4M parametros.

No se documenta en la informacion disponible el numero de tokens o horas de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La conversion se valido contra el TorchScript original: el decodificador coincide con diferencia maxima absoluta de 0.0 (1.9e-6 tras restaurar weight norm), el extractor con diferencia relativa maxima de ~1e-6, y el pipeline completo sobre tres llamadas de telefonia publicas de CallHome alcanza SNR de 47.4-50.9 dB frente a la exportacion CUDA original, con correlacion >= 0.99999. Como referencia, la exportacion CPU original frente a la CUDA da 41.5-47.2 dB, de modo que la conversion reproduce el modelo con la misma fidelidad con la que sus propias exportaciones coinciden entre si.

Una advertencia tecnica documentada por el autor: PEFT no conservaba los 16 sesgos de `output_dense` entrenados junto al LoRA en el ciclo `save_pretrained` / `PeftModel.from_pretrained`, lo que degradaba el SNR a 8-12 dB. Este repositorio almacena todos los tensores directamente para evitar ese problema.

## Capacidades

- Restauracion de voz: recuperacion de audio degradado (ruido, reverberacion, artefactos de compresion, perdidas de paquetes en telefonia).
- Mejora de voz (speech enhancement) con salida a 48 kHz a partir de entrada a 16 kHz.
- Procesamiento de audio de telefonia y llamadas de baja calidad (validado sobre llamadas de CallHome).
- Inferencia en PyTorch con `transformers` (`Wav2Vec2BertModel.from_pretrained` con `subfolder="feature_extractor"`) y `descript-audio-codec`.
- Fine-tuning: el extractor se ofrece con el LoRA sin fusionar (`feature_extractor_lora.safetensors`) para reentrenamiento con PEFT.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Restauracion de grabaciones de telefonia: el modelo toma audio a 16 kHz y devuelve voz limpia a 48 kHz, adecuado para limpiar llamadas de centros de atencion o grabaciones de CallHome antes de transcripcion o analisis.
- Preprocesado para ASR: aplicar `restore()` antes de un sistema de reconocimiento de voz reduce ruido y reverberacion, lo que puede mejorar la tasa de error en entornos ruidosos.
- Mejora de audio para podcast y grabaciones caseras: recuperacion de voz con ruido de fondo o reverberacion de sala en contenido hablado.
- Fine-tuning por dominio: al disponer de pesos entrenables (`lora=True`), se puede adaptar el extractor a un dominio concreto (por ejemplo, un codec telefonico especifico o un tipo de ruido particular) con un dataset pequeno.
- Limpieza de archivos historicos digitalizados: restauracion de grabaciones antiguas o de baja tasa de bits para archivo y difusion.
- Evaluacion y reproduccion de investigacion: el pipeline `restore(wav, sr, fe, dec)` permite comparar resultados frente al TorchScript original con fidelidad verificada (SNR 47-51 dB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son las comprobaciones de fidelidad de la conversion frente al TorchScript original:

| Comprobacion | Resultado |
|---|---|
| Decodificador, mismas caracteristicas de entrada | Diferencia maxima absoluta 0.0 (1.9e-6 tras restaurar weight norm) |
| Extractor, entrada aleatoria de 120 y 1.250 tramas | Diferencia relativa maxima ~1e-6 |
| Pipeline completo, 2 min de 3 llamadas CallHome | SNR 47.4-50.9 dB frente a exportacion CUDA, correlacion >= 0.99999 |
| Referencia: exportacion CPU original vs CUDA original | SNR 41.5-47.2 dB |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio pesa 1.8 GB y el decodificador tiene 52.4M parametros, por lo que la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU CUDA con al menos unos pocos GB de VRAM; el ejemplo de uso carga en `device="cuda"`. No se especifican modelos concretos (A100, H100, RTX 4090).
- Cabe en GPU consumer: si, dado el tamano del repositorio (1.8 GB) y los 52.4M parametros del decodificador.
- Opciones de despliegue: PyTorch con `transformers`, `safetensors`, `descript-audio-codec`, `torchaudio`, `numpy` y `peft` (para `lora=True`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos de restauracion de voz. Como referencia interna, el unico punto de comparacion documentado es el propio sidon-v0.1 en formato TorchScript congelado, frente al cual esta conversion mantiene una fidelidad de 47.4-50.9 dB de SNR y anade la capacidad de fine-tuning.

## Limitaciones y advertencias

- Conversion no oficial: los pesos son de Wataru Nakata y Yuki Saito; este repositorio solo cambia el formato. Cualquier cita o credito debe dirigirse a los autores originales.
- No se documentan sesgos conocidos, pero al ser un modelo de restauracion de voz puede introducir artefactos o distorsion en dominios alejados de los datos de entrenamiento (telefonia, CallHome).
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero si puede reconstruir contenido de voz de forma incorrecta en segmentos muy degradados.
- Limitaciones de contexto o idioma: no disponibles; el modelo opera sobre audio a 16 kHz y no se especifican restricciones de idioma.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia de la dependencia `descript-audio-codec` y de `facebook/w2v-bert-2.0` (MIT) en produccion.
- Caveat importante para produccion: el ciclo de guardado/carga de PEFT no conserva los 16 sesgos de `output_dense` entrenados con el LoRA; si se reentrena y se guarda con `save_pretrained`, el SNR puede caer a 8-12 dB. Hay que almacenar los tensores directamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/huseinzolkepliscicom/sidon-v0.1-trainable
- Modelo original sidon-v0.1: https://huggingface.co/sarulab-speech/sidon-v0.1
- Modelo base w2v-BERT 2.0: https://huggingface.co/facebook/w2v-bert-2.0
