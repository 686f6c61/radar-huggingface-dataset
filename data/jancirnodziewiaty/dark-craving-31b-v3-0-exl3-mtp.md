# jancirnodziewiaty/Dark-Craving-31B-v3.0-exl3-mtp

## Resumen

Dark-Craving-31B-v3.0-exl3-mtp es una distribucion cuantizada en formato exl3 del modelo de ajuste fino ReadyArt/Dark-Craving-31B-v3.0, publicada por el usuario jancirnodziewiaty. No se trata de un modelo entrenado desde cero, sino de un "shelf" de pesos cuantizados a 2,5 bits por peso (escala mul 1,25) acompanados de un drafter MTP (multi-token prediction) de 4 capas convertido tambien a exl3, pensado para acelerar la decodificacion especulativa sobre el modelo base.

El modelo subyacente es de 31B parametros y, segun la model card, esta construido sobre una base de la familia Gemma, dado que el drafter procede de google/gemma-4-31B-it-assistant y se comparte entre las cuantizaciones basadas en Gemma de esta serie. La relevancia practica esta en el empaquetado: la variante de 2,5 bpw ocupa 12,6 GiB y, segun el autor, cabe en una tarjeta de 16 GB manteniendo contexto de aproximadamente 131k tokens con MTP activo.

El repositorio es de tipo cuantizado (tag `quantized`), con pesos en safetensors, y no incluye informacion sobre licencia, idiomas ni pipeline en los metadatos de Hugging Face. El uso requiere exllamav3 como cargador, y los pesos heredan la licencia del modelo base enlazado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base de la familia Gemma; detalles no disponibles) |
| Parametros totales | 31B (segun nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | ~131k tokens con MTP drafting en 2,5 bpw (segun autor) |
| Tipos de cuantizacion | exl3 2,5 bpw (scale mul 1,25); drafter MTP en exl3 4 capas |
| Idiomas soportados | no disponible |
| Licencia | no disponible en metadatos; hereda la del modelo base ReadyArt/Dark-Craving-31B-v3.0 |
| Formato de pesos | safetensors (exl3); dos shards mas indice para el modelo, 0,31 GiB para el drafter |

## Arquitectura y entrenamiento

La ficha corresponde a una cuantizacion, no a un entrenamiento. El modelo base es ReadyArt/Dark-Craving-31B-v3.0, un ajuste fino de 31B parametros que, por la procedencia del drafter (google/gemma-4-31B-it-assistant), se infiere que parte de una arquitectura Gemma. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el ajuste fino original.

La innovacion tecnica del paquete es la combinacion de cuantizacion exl3 de 2,5 bits por peso con un drafter MTP de 4 capas en exl3. El drafter se convierte desde el cabezal MTP upstream de google/gemma-4-31B-it-assistant y se comparte entre las cuantizaciones Gemma de esta serie, sin ajuste por finetune. La decodificacion especulativa con MTP permite reducir el coste por token generado manteniendo el contexto largo en tarjetas de 16 GB.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base de 31B (capacidades concretas no documentadas en la model card).
- Decodificacion especulativa mediante drafter MTP de 4 capas para acelerar la generacion.
- Soporte de contexto largo (~131k tokens) en la variante de 2,5 bpw.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia en tarjetas de 16 GB: la variante de 2,5 bpw (12,6 GiB) permite ejecutar un modelo de 31B en GPUs consumer con 16 GB de VRAM, algo inviable con pesos en precision completa.
- Despliegue con contexto largo: el autor indica ~131k tokens de contexto con MTP drafting, adecuado para procesar documentos extensos o conversaciones multi-turno largas en un solo paso.
- Aceleracion de generacion con MTP: el drafter de 4 capas permite decodificacion especulativa, util en pipelines de generacion interactiva donde la latencia por token es critica.
- Experimentacion con cuantizacion exl3: sirve como referencia para evaluar la calidad de 2,5 bpw frente a otras cuantizaciones sobre el mismo modelo base.
- Investigacion sobre drafters MTP compartidos: al reutilizarse el drafter entre cuantizaciones Gemma de la serie, permite estudiar el impacto del drafter en distintos finetunes.
- Evaluacion comparativa de finetunes: al estar el modelo base enlazado, se puede comparar el rendimiento del finetune Dark-Craving frente a otras variantes sobre la misma arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,6 GiB para el modelo en 2,5 bpw mas 0,31 GiB para el drafter MTP; en total unos 12,9 GiB de pesos, con margen adicional para cache KV segun contexto.
- GPU recomendadas: tarjetas de 16 GB o superiores; el autor indica que la variante de 2,5 bpw cabe en una tarjeta de 16 GB con MTP y ~131k de contexto.
- GPU consumer: si, en modelos con 16 GB de VRAM (por ejemplo, RTX 4080, RTX 4060 Ti 16 GB, RTX 5070 Ti y similares).
- Despliegue: requiere exllamav3 como cargador; se carga el modelo desde la carpeta de cuantizacion y se adjunta el drafter desde `mtp-b4/`.
- Latencia y throughput: no disponibles en la informacion proporcionada; el uso de MTP esta orientado a mejorar la velocidad de decodificacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dark-Craving-31B-v3.0-exl3-mtp | 31B | ~131k (2,5 bpw, con MTP) | exl3 2,5 bpw | hereda del base (no disponible) | Hugging Face |
| ReadyArt/Dark-Craving-31B-v3.0 | 31B | no disponible | pesos originales | no disponible | Hugging Face |
| google/gemma-4-31B-it-assistant | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bpw puede degradar la calidad frente a pesos en mayor precision; no se aportan evaluaciones que cuantifiquen esa perdida.
- El drafter MTP se comparte entre finetunes y no se ajusta por modelo, por lo que su eficacia puede variar segun el finetune concreto.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion proporcionada.
- La licencia no aparece en los metadatos; los pesos heredan la del modelo base, por lo que es imprescindible revisar la licencia de ReadyArt/Dark-Craving-31B-v3.0 antes de cualquier uso comercial.
- Requiere exllamav3; no es compatible directamente con otros runners como llama.cpp, vLLM u Ollama sin conversion adicional.
- El repositorio tiene 0 descargas y 0 likes, y no hay pipeline ni idiomas declarados, lo que limita la validacion por parte de la comunidad.
- El contexto de ~131k depende de la configuracion de cache KV y de la VRAM disponible; en tarjetas de 16 GB el margen es ajustado.

## Enlaces

- Hugging Face: https://huggingface.co/jancirnodziewiaty/Dark-Craving-31B-v3.0-exl3-mtp
- Modelo base: https://huggingface.co/ReadyArt/Dark-Craving-31B-v3.0
- Origen del drafter: https://huggingface.co/google/gemma-4-31B-it-assistant
- Cargador exllamav3: https://github.com/turboderp-org/exllamav3
