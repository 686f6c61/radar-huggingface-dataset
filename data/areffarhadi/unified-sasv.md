# areffarhadi/unified-SASV

## Resumen

Unified SASV (Unified Shared Encoder, USE) es un conjunto de checkpoints para verificación de hablante con detección de spoofing (spoofing-aware speaker verification, SASV). Lo desarrolla Aref Farhadipour y colaboradores (Idiap Research Institute y Universidad de Zúrich, según la afiliación de los autores en la publicación), y se presentó en IEEE SLT 2026. Resuelve el problema de verificar simultáneamente que un audio pertenece al hablante reclamado y que no es un audio sintético o manipulado (deepfake, replay, conversión de voz o síntesis TTS).

La innovación principal es compartir un único encoder W2V-BERT 2.0 congelado entre dos ramas de tarea: una rama de verificación de hablante (ASV) y una rama de contramedidas anti-spoofing (CM). Cada rama se guía mediante prompts híbridos (tokens regulares más wavelets de Haar) inyectados en las 24 capas del backbone, de modo que solo se entrenan los prompts y las cabezas, con un coste de parámetros muy reducido (del orden de 1-6 millones por rama).

El modelo es relevante porque unifica en un solo backbone dos tareas que tradicionalmente se abordan con sistemas separados, mantiene el encoder base congelado (lo que abarata el entrenamiento y el despliegue) y combina las puntuaciones de ambas ramas con una regla sin parámetros. El repositorio es pequeño (0,1 GB) porque solo almacena prompts y cabezas; los pesos del backbone se descargan aparte desde facebook/w2v-bert-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder W2V-BERT 2.0 congelado + dos ramas (ASV y CM) con prompt tuning híbrido (tokens regulares + wavelets de Haar) en las 24 capas |
| Parámetros totales | No disponible (depende del backbone W2V-BERT 2.0 más prompts y cabezas; el repo almacena 0,97M + 5,50M entrenables en spoofceleb y 1,29M + 5,50M en asvspoof5) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; la entrada se trunca a los primeros 64.600 muestras (~4 s a 16 kHz) |
| Tipos de cuantización | No disponible (pesos en safetensors de precisión completa; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | No disponible (el modelo opera sobre características acústicas, no sobre texto; no se declaran idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (config.json + model.safetensors por carpeta) |

## Arquitectura y entrenamiento

El sistema parte de W2V-BERT 2.0 (facebook/w2v-bert-2.0) como encoder compartido y congelado. Sobre él se inyectan, en cada una de las 24 capas, prompts híbridos compuestos por tokens regulares y wavelets de Haar; estos prompts son lo único que se entrena junto con las cabezas de cada rama. La rama ASV emplea una cabeza MHFA (multi-head feature aggregation) con fusión por capas que produce un embedding de hablante de 256 dimensiones entrenado con ArcFace. La rama CM usa atención entre capas, pooling atencional y DSU (data-dependent score uncertainty) para clasificar entre audio bona fide y spoof.

Se publican dos checkpoints. El de spoofceleb usa 6 + 4 tokens de prompt por capa en ambas ramas y se entrena con VoxCeleb2 más el conjunto de entrenamiento de SpoofCeleb (rama ASV) y con el train de SpoofCeleb (rama CM). El de asvspoof5 usa 15 + 8 tokens por capa en la rama ASV y 6 + 4 en la CM, entrenado sobre ASVspoof5 con aumentación RawBoost y de códec. La combinación de puntuaciones en inferencia es una regla sin parámetros: s_SASV = sigmoid(cos(e_enroll, e_test)) · P(bona fide | test). La entrada se normaliza a media cero y varianza unitaria y se repite si dura menos de ~4 s.

## Capacidades

- Verificación de hablante (ASV): compara un audio de enrolamiento con uno de test y produce un embedding de 256 dimensiones y una similitud coseno.
- Detección de spoofing (CM): clasifica un audio como bona fide o spoof, cubriendo ataques de síntesis, conversión de voz, replay y manipulación por códec.
- Verificación conjunta SASV: combina ambas señales en una única puntuación que exige simultáneamente identidad correcta y audio auténtico.
- Detección de deepfakes de audio: la rama CM puede usarse de forma independiente para señalar audio sintético.
- Procesamiento de audio a 16 kHz con truncado a ~4 s; no procesa audio de forma nativa a otras frecuencias sin remuestreo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo discriminativo de audio, no generativo de texto.
- Capacidades multilingües: no aplica ni se documentan; el modelo no depende del idioma del contenido.

## Casos de uso

- Autenticación biométrica por voz: en un sistema de acceso, se enrola al usuario y en cada intento se calcula la puntuación SASV; el modelo rechaza tanto a impostores como a audios sintetizados, lo que mitiga ataques de suplantación con voz clonada.
- Antifraude en banca telefónica: durante una llamada, se verifica que la voz coincide con el cliente registrado y que no procede de un TTS o de una conversión de voz, usando la rama CM como filtro previo a operaciones sensibles.
- Moderación de contenido y detección de deepfakes: la rama CM se aplica por separado a audios subidos a plataformas para marcar posibles voces sintéticas antes de su publicación.
- Verificación en kioscos o dispositivos de borde: al mantener el backbone congelado y almacenar solo prompts y cabezas (repo de 0,1 GB), el despliegue es ligero y permite actualizar la tarea sustituyendo únicamente los checkpoints de prompts.
- Evaluación de sistemas de altavoz y pipelines de datos: sirve como componente de control de calidad para descartar grabaciones sintéticas o de hablante incorrecto en la construcción de corpus de voz.
- Investigación en contramedidas: los dos checkpoints (SpoofCeleb y ASVspoof5) permiten reproducir experimentos y comparar estrategias de prompt tuning y aumentación (RawBoost, códec) sobre un mismo backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone W2V-BERT 2.0 es el componente dominante y el repo solo añade prompts y cabezas de tamaño reducido (0,97M-1,29M + 5,50M parámetros entrenables).
- GPU recomendadas: no se especifican en la información disponible; el ejemplo de uso emplea `device="cuda"` sin indicar modelo de GPU.
- ¿Cabe en GPU de consumo? No confirmado en la documentación; el tamaño reducido del checkpoint (0,1 GB) sugiere que es viable, pero no se aportan cifras de VRAM.
- Opciones de despliegue: inferencia vía PyTorch con el paquete `usasv` y el script `inference.py` del repositorio GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de audio discriminativo).
- Latencia y throughput: no disponibles. La entrada se limita a ~4 s de audio, lo que acota el coste por inferencia.

## Comparativa con modelos similares

| Modelo | Tarea | Backbone | Parámetros entrenables | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unified SASV (este) | SASV (ASV + CM) | W2V-BERT 2.0 congelado | 0,97M-1,29M (ASV) + 5,50M (CM) | MIT | Hugging Face + GitHub |
| Sistemas SASV clásicos (p. ej. basados en ECAPA-TDNN + AASIST) | SASV | Encoders separados por tarea | No disponible | Varía | Repositorios académicos |
| W2V-BERT 2.0 (facebook) | Representaciones de voz / ASR | W2V-BERT 2.0 | Backbone completo (fine-tuning) | No disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo por género, edad, acento o idioma; el rendimiento puede degradarse en dominios acústicos alejados de SpoofCeleb o ASVspoof5.
- Riesgo de alucinación: no aplica en sentido generativo, pero la rama CM puede producir falsos positivos o falsos negativos ante ataques no vistos (nuevos algoritmos TTS o de conversión de voz).
- Limitaciones de contexto: la entrada se trunca a los primeros 64.600 muestras (~4 s); audios más largos pierden información y los más cortos se repiten artificialmente, lo que puede alterar la puntuación.
- Restricciones de licencia: MIT permite uso comercial, pero el backbone W2V-BERT 2.0 se descarga por separado y su licencia debe verificarse de forma independiente.
- Caveat para producción: el modelo está orientado a investigación (checkpoint de conferencia, 0 descargas y 0 likes en el momento de la ficha); no se documentan umbrales calibrados, tasas de error ni protocolos de evaluación en producción.
- Dependencia de la versión del backbone: los prompts se entrenaron contra una versión concreta de facebook/w2v-bert-2.0; cambios en ese repositorio pueden romper la compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/areffarhadi/unified-SASV
- Repositorio GitHub: https://github.com/areffarhadi/unified-SASV
- Paper (arXiv): https://arxiv.org/abs/2610.08845
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
