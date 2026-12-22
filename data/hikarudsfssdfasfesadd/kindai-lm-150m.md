# Hikarudsfssdfasfesadd/Kindai-LM-150M

## Resumen

Kindai-LM-150M es un modelo de lenguaje de 150 millones de parametros entrenado desde cero por el usuario Hikarudsfssdfasfesadd (proyecto personal, sin afiliacion institucional conocida) exclusivamente con texto japones escrito entre la era Meiji y el final de la Segunda Guerra Mundial (aproximadamente 1868-1945). No es un ajuste fino de un modelo existente: tanto los pesos como el vocabulario (SentencePiece BPE de 32.000 tokens) se construyeron partiendo de cero sobre un corpus historico.

El modelo sigue una arquitectura tipo Llama (20 capas, hidden 768, 12 cabezas de atencion con 4 cabezas KV, FFN 2048) y se entreno con 2.470 millones de tokens procedentes de libros de dominio publico de la Biblioteca Nacional de Japon (NDL) y de Aozora Bunko, filtrando por contenido para eliminar vocabulario y ortografia posteriores a 1945. Su interes radica en ser un ejercicio de "capsula del tiempo" linguistico: escribe en ortografia prebélica (kanji antiguos y kana historico) y desconoce conceptos como la bomba atomica, la television o internet.

Es relevante como caso practico de entrenamiento reproducible de bajo coste (una sola A100 de 40 GB durante unas 6,3 horas en Google Colab), como herramienta para investigacion en linguistica historica japonesa y como demostracion de filtrado de corpus por epoca. No esta orientado a uso conversacional ni a tareas factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (`LlamaForCausalLM`) |
| Parametros totales | 150.436.608 (150M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | ONNX con `dtype: "q8"` (aproximadamente 170 MB); pesos safetensors en bf16/fp32 segun el repo (1,5 GB) |
| Idiomas soportados | japones (ja), en ortografia historica pre-1945 |
| Licencia | Apache-2.0 (pesos y codigo) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la configuracion estandar de Llama: 20 capas, dimension oculta 768, 12 cabezas de atencion con 4 cabezas KV (GQA), dimension de FFN 2048 y un vocabulario de 32.000 tokens creado con SentencePiece BPE con byte fallback, entrenado especificamente sobre el corpus historico. La longitud de contexto es de 1.024 tokens.

El entrenamiento se realizo en una unica A100 de 40 GB en Google Colab durante aproximadamente 6,3 horas, procesando unos 2.720 millones de tokens (1,1 epocas sobre 2.470 millones de tokens de entrenamiento; 10,3 millones de validacion) en 5.182 pasos de 520.000 tokens cada uno. Se uso bf16, `torch.compile`, optimizador Muon para matrices y AdamW para el resto, y un schedule de learning rate WSD (warmup-stable-decay) con decaimiento en el ultimo 20% del entrenamiento. La perdida de validacion final fue 4,30 (perplejidad aproximada de 73 por token).

El corpus combina dos fuentes: el texto OCR de libros de dominio publico de la NDL (unos 4.000 millones de caracteres) y 4.687 obras de Aozora Bunko en ortografia historica (unos 39 millones de caracteres). Como los metadatos bibliograficos de la NDL no eran fiables, el filtrado por epoca se hizo sobre el contenido: se exigio una proporcion de kanji antiguos superior al 60% en los pares con forma moderna, se excluyeron libros que contuvieran terminos posteriores a 1945 (por ejemplo, "日本國憲法", "進駐軍", "原子爆彈", "自衞隊", "テレビ") y se descartaron fragmentos con OCR degradado.

## Capacidades

- Generacion de texto en japones con ortografia prebelica (kanji antiguos y kana historico), como continuacion de un prompt.
- Estilo de prosa de epoca: libros, articulos, formularios y correspondencia de los siglos XIX y principios del XX.
- Generacion en formato de preguntas y respuestas si se induce con la estructura "問。〜とは何ぞや。答。" (no es un modelo de chat).
- Continuacion de texto con coherencia local de frase o parrafo; no mantiene el hilo en textos largos.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento (no hay etiquetas think).
- No dispone de capacidades multimodales (vision, audio).
- Capacidad multilingue limitada al japones; no se documenta soporte de otros idiomas.
- Ejecutable en navegador y Node.js mediante Transformers.js con el export ONNX.

## Casos de uso

- Investigacion linguistica historica: generar muestras de japones de epoca para estudiar ortografia, vocabulario y estilo de los periodos Meiji, Taisho y principios de Showa, usando el modelo como generador controlado de texto con caracteristicas de epoca.
- Ensenanza de ortografia historica (kyujitai y kyukana): producir ejemplos de frases en kanji antiguos y kana historico para practicar lectura y transliteracion a la ortografia moderna.
- Generacion de textos para ambientacion historica: crear parrafos, cartas o avisos ficticios con registro de epoca para proyectos de ficcion historica o juegos ambientados antes de 1945.
- Demostracion educativa de "capsula del tiempo" linguistico: ilustrar como un modelo entrenado solo con un corte temporal produce respuestas anacronicas (por ejemplo, describir "テレビジョン" como un animal), util para explicar sesgos de corpus y dependencia de datos.
- Prototipado de pipelines de entrenamiento de bajo coste: servir como referencia reproducible de un entrenamiento from-scratch de 150M en una sola GPU de 40 GB con Muon y WSD, para validar recetas antes de escalar.
- Pruebas de filtrado de corpus por epoca: usar el modelo como sonda para evaluar si un filtro de vocabulario y de proporcion de kanji antiguos elimina eficazmente el contenido posterior a 1945.
- Generacion de texto en el navegador: integrar el export ONNX (q8, aproximadamente 170 MB) con Transformers.js en demos web o extensiones sin backend, para continuar frases cortas en japones historico.
- Sintesis de voz historica combinada: alimentar el texto generado a Irodori-TTS-Kyukana (LoRA del mismo autor) para leer en voz alta kana historico con la pronunciacion moderna correcta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion final de 4,30 (perplejidad aproximada de 73 por token) sobre el corpus de validacion propio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,6 GB en bf16/fp16 para los pesos (150M parametros), mas el coste de la cache KV para 1.024 tokens (pequeno, con 4 cabezas KV y 20 capas); en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- GPU recomendadas: cualquier GPU moderna; para entrenamiento se uso una A100 de 40 GB, pero la inferencia funciona en GTX 1060, RTX 3060, RTX 4090 o superiores.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM; el export ONNX q8 (aproximadamente 170 MB) puede ejecutarse incluso en CPU o en navegador.
- Opciones de despliegue: `transformers` (Python), Transformers.js con el export ONNX, Text Generation Inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), y en general cualquier runtime compatible con modelos Llama (llama.cpp, Ollama, vLLM) si se convierte a GGUF.
- Latencia y throughput estimados: no disponible; el autor indica un entrenamiento de 5.182 pasos en 6,3 horas en una A100, pero no publica cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kindai-LM-150M | 150M | 1.024 tokens | From-scratch, japones pre-1945 (2,47B tokens) | Apache-2.0 | Hugging Face (safetensors, ONNX) |
| TimeCapsuleLLM (proyecto de referencia citado por el autor) | no disponible | no disponible | From-scratch sobre corpus historico en ingles | no disponible | no disponible |
| Modelos japoneses pequenos de proposito general (por ejemplo, GPT-2 japones de 125M-150M) | 125M-150M | 1.024 tokens | Preentrenamiento en japones moderno | variable (MIT/Apache en algunos) | Hugging Face |

La comparativa cuantitativa con benchmarks no esta disponible. Frente a los modelos japoneses pequenos de proposito general, Kindai-LM-150M se distingue por el corte temporal estricto del corpus (pre-1945) y por la ortografia historica, no por el rendimiento en tareas generales.

## Limitaciones y advertencias

- Reproduce los sesgos de su epoca: pueden aparecer expresiones y planteamientos militaristas, colonialistas y discriminatorios propios de los textos de 1868-1945. El autor lo declara como material historico y no como respaldo de esas ideas.
- No es fiable para datos factuales: con 150M de parametros genera contenido verosimil pero inventado, incluidas definiciones erroneas de conceptos modernos.
- Ruido de OCR: errores tipograficos heredados del corpus, numeros de pagina incrustados (por ejemplo, "一一八") y saltos de tema a mitad de frase.
- El filtrado por epoca se hizo por contenido, por lo que puede haber una pequena proporcion de texto posterior a 1945.
- Modelo base sin ajuste por instrucciones: no responde preguntas ni sigue ordenes; solo continua texto.
- Coherencia limitada a frases o parrafos cortos por el tamano del modelo y el contexto de 1.024 tokens.
- Licencia Apache-2.0 para pesos y codigo; los textos de entrenamiento son de dominio publico (NDL) y CC BY 4.0 (aozorabunko-clean), por lo que se recomienda mantener la atribucion descrita en la model card.
- Uso comercial permitido por la licencia, pero no recomendado en produccion para tareas factuales, conversacionales o de atencion al cliente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hikarudsfssdfasfesadd/Kindai-LM-150M
- Demo en navegador (Space): https://huggingface.co/spaces/Hikarudsfssdfasfesadd/Kindai-LM
- Dataset NDL: https://huggingface.co/datasets/team-hatakeyama-phase2/ndlj_tosho_1
- Dataset Aozora Bunko: https://huggingface.co/datasets/globis-university/aozorabunko-clean
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Proyecto hermano de sintesis de voz: https://huggingface.co/Hikarudsfssdfasfesadd/Irodori-TTS-Kyukana
