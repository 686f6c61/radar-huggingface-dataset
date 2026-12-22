# muhib-karim/shobdo-v3-asr-qwen

## Resumen

Shobdo-ASR-v3-Qwen es un adaptador LoRA PEFT publicado por Muhib Karim que se apoya en el modelo base Qwen/Qwen3-ASR-1.7B (Apache-2.0) para reconocimiento automático del habla (ASR) en bengalí y en habla con mezcla de idiomas (code-mixed) bengalí-inglés. Forma parte del ecosistema Shobdo v3.5, una familia de modelos de ASR de arquitecturas diversas para bengalí, y aporta una alternativa no basada en Whisper al problema del ASR de bajo recurso.

El adaptador se ha entrenado sobre un corpus propio (muhib-karim/shobdo-v3-asr-corpus) combinado con conjuntos públicos como Shrutilipi, SUBAK.KO, Common Voice 22, Ben-10 y FLEURS. La versión evaluada corresponde al paso 3500, con un WER compuesto del 34,29 % sobre cinco particiones de test retenidas de bengalí. Su relevancia actual radica en que cubre bengalí estándar, bengalí de Bangladés y voz telefónica ruidosa, con licencia Apache-2.0 tanto del adaptador como del modelo base, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre Qwen/Qwen3-ASR-1.7B (transformer; los tags incluyen wav2vec2-bert) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no inferir tamano de pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Bengalí (bn) e inglés (en), incluyendo habla code-mixed |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) montado sobre el modelo base Qwen/Qwen3-ASR-1.7B de Alibaba Qwen Team. El repositorio declara la librería `peft` y los tags incluyen `wav2vec2-bert` y `qwen3-asr`, lo que indica una arquitectura de ASR basada en transformer con representaciones de audio tipo wav2vec2-BERT y un backbone de lenguaje Qwen3. El checkpoint destacado corresponde al paso 3500 de entrenamiento.

El entrenamiento se realizó sobre el corpus propio muhib-karim/shobdo-v3-asr-corpus junto con datasets públicos: amithm3/shrutilipi, SUST-CSE-Speech/SUBAK.KO, fsicoli/common_voice_22_0, bengaliAI/Ben-10 y google/fleurs. La evaluación se hizo sobre las mismas cinco particiones retenidas de bengalí que el resto de la familia Shobdo-ASR-v3, con splits sin fuga de datos (zero-leakage). No se dispone de información sobre el número de tokens de audio, la composición exacta del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en bengalí estándar y bengalí de Bangladés.
- Transcripción de habla code-mixed bengalí-inglés.
- Reconocimiento en condiciones de voz telefónica con ruido (evaluado a 5 dB SNR).
- Soporte de variantes dialectales regionales de Bangladés (evaluado en Ben-10).
- Integración mediante la librería PEFT sobre el modelo base Qwen3-ASR-1.7B.
- No se documentan capacidades de tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Transcripción de llamadas de atención al cliente en bengalí: el modelo está evaluado específicamente en voz telefónica ruidosa (SUBAK.KO Telephony 5 dB, WER 43,29 %), por lo que es adecuado para grabaciones de call center con calidad degradada.
- Subtitulado y transcripción de contenido audiovisual en bengalí: con un WER del 21,40 % en FLEURS bn_in, puede emplearse para generar subtítulos en vídeos y podcasts en bengalí estándar.
- Sistemas de dictado y voz a texto para usuarios bengalíes: el CER del 6,95 % en FLEURS indica una precisión de caracteres razonable para interfaces de dictado en aplicaciones de productividad.
- Procesamiento de corpus de investigación en bengalí: al ser un adaptador Apache-2.0 entrenado sobre datasets públicos, sirve para construir pipelines de transcripción de corpus lingüísticos con habla code-mixed bengalí-inglés.
- Evaluación comparativa de arquitecturas ASR no-Whisper: el modelo se presenta explícitamente como una arquitectura diversa dentro del ecosistema Shobdo v3.5, útil para benchmarks de ASR en bengalí frente a modelos basados en Whisper.
- Transcripción de audio de dominio público y datasets de Common Voice: con un WER del 28,71 % en Common Voice bn, es adecuado para etiquetado automático de datos de voz de calidad variable.

## Benchmarks y rendimiento

Resultados declarados por el autor (checkpoint paso 3500, WER compuesto 34,29 %; métricas no verificadas):

| Split | WER | CER | N |
|---|---|---|---|
| FLEURS bn_in test | 21,40 % | 6,95 % | 100 |
| SUBAK.KO bn-BD test | 23,85 % | 7,52 % | 100 |
| SUBAK.KO Telephony 5 dB | 43,29 % | 19,58 % | 100 |
| Ben-10 Regional BD Dialect | 79,74 % | 45,06 % | 100 |
| Common Voice bn test | 28,71 % | 10,87 % | 100 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parámetros no está verificado; el tamaño del repo es de 5,8 GB, pero no debe inferirse VRAM a partir de él).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT sobre Qwen/Qwen3-ASR-1.7B, requiere cargar el modelo base más el adaptador con la librería `peft`; no se documentan opciones de despliegue como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo se presenta como una arquitectura no-Whisper dentro del ecosistema Shobdo v3.5, pero no se incluyen métricas de los modelos alternativos de esa familia ni de otros modelos ASR de bengalí.

## Limitaciones y advertencias

- El rendimiento cae notablemente en dialectos regionales de Bangladés: WER del 79,74 % y CER del 45,06 % en Ben-10, lo que limita su uso en habla dialectal.
- El rendimiento en voz telefónica ruidosa (5 dB) es sensiblemente peor que en condiciones limpias (WER 43,29 % frente a 23,85 % en SUBAK.KO bn-BD).
- Las métricas declaradas no están verificadas (verified: false) y proceden del propio autor.
- El tamaño de las particiones de evaluación es de 100 muestras por split, lo que reduce la robustez estadística de los resultados.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, pero al ser un modelo de ASR puede producir transcripciones erróneas o inventadas en audio de baja calidad.
- La licencia Apache-2.0 del adaptador y del modelo base permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribución más allá de la cita solicitada.
- No se dispone de información sobre la longitud de contexto de audio soportada ni sobre el rendimiento en inglés puro.

## Enlaces

- Hugging Face: https://huggingface.co/muhib-karim/shobdo-v3-asr-qwen
- Código Shobdo: https://github.com/muhib-karim/shobdo
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Dataset propio: https://huggingface.co/datasets/muhib-karim/shobdo-v3-asr-corpus
- Shrutilipi: https://huggingface.co/datasets/amithm3/shrutilipi
- SUBAK.KO: https://huggingface.co/datasets/SUST-CSE-Speech/SUBAK.KO
- Common Voice 22: https://huggingface.co/datasets/fsicoli/common_voice_22_0
- Ben-10: https://huggingface.co/datasets/bengaliAI/Ben-10
- FLEURS: https://huggingface.co/datasets/google/fleurs
