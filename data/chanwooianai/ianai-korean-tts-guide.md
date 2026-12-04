# chanwooIANAI/ianai-korean-tts-guide

## Resumen

`ianai-korean-tts-guide` no es un modelo de pesos, sino un repositorio documental publicado por IANAI Korea Co., Ltd. (equipo de I+D de IA) en el que se recogen las recetas de entrenamiento, la metodología de evaluación y las lecciones aprendidas al adaptar tres sistemas de síntesis de voz (StyleTTS2, VoxCPM2 y CosyVoice3) al coreano para un agente de voz en tiempo real. El trabajo se ejecutó sobre cuatro GPU NVIDIA H100 de 80 GB cedidas por el programa de apoyo a la computación de alto rendimiento 2026 del NIPA (National IT Industry Promotion Agency, República de Corea).

El repositorio contiene cuatro capítulos en Markdown (uno por modelo más un capítulo transversal de evaluación) y tres ficheros YAML con hiperparámetros aislados, sin rutas ni datos. La model card es explícita: no se incluyen pesos, datos de entrenamiento ni muestras de audio, y las recetas se publican únicamente como referencia para investigadores y desarrolladores que quieran reproducir el flujo con sus propios datos.

Su relevancia actual es metodológica: documenta un protocolo de aceptación de checkpoints basado en evaluación held-out con intervalos de confianza pareados, reglas de decisión fijadas antes de ver resultados y separación entre conjunto de calibración y holdout final, algo poco habitual en guías de fine-tuning de TTS. La licencia es CC BY 4.0 y los idiomas declarados son inglés y coreano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio documental (guía + recetas YAML) sobre StyleTTS2, VoxCPM2 y CosyVoice3 |
| Parámetros totales | No disponible (no se publican pesos) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) y coreano (ko); el coreano es el objetivo principal de las recetas |
| Licencia | CC BY 4.0 |
| Formato de pesos | No aplica: Markdown y YAML; no se distribuyen safetensors, GGUF ni ONNX |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio, sino que documenta el ajuste fino de tres arquitecturas TTS preexistentes. StyleTTS2 se aborda en una segunda etapa de entrenamiento orientada a naturalidad en coreano. VoxCPM2 se adapta mediante LoRA y un entrenador de prosodia dedicado. CosyVoice3 se ajusta con LoRA sobre el módulo LLM, con una receta específica para acento inglés y estilo conversacional coreano (`cosyvoice3_llm_lora_kl.yaml`).

El entorno documentado es de cuatro NVIDIA H100 de 80 GB con almacenamiento compartido NFS (datasets y checkpoints fuera del disco local), PyTorch y Hugging Face Transformers. Para CosyVoice3 se fijan torch 2.3.1, torchaudio 2.3.1, transformers 4.51.3 y onnxruntime 1.18.0, con el commit del repositorio upstream anclado y verificado al arranque. Los datos coreanos proceden de corpus de investigación no comerciales (se mencionan AI Hub y LibriTTS-R, cada uno con sus propios términos) y no se redistribuyen.

La innovación destacable es el protocolo de evaluación: textos fijos, audio de referencia y semillas fijadas por comparación, comparación de salidas con adaptador activado y desactivado mediante hash del PCM decodificado, dimensionado del conjunto de test a partir de la semianchura del intervalo de confianza pareado que exige el umbral de decisión, y separación estricta entre conjunto de calibración para selección de checkpoint y holdout abierto una sola vez.

## Capacidades

- Documentación de recetas de fine-tuning para tres familias TTS: StyleTTS2 (segunda etapa), VoxCPM2 (LoRA + entrenador de prosodia) y CosyVoice3 (LoRA sobre LLM).
- Ficheros de hiperparámetros independientes en YAML, reutilizables como plantilla en configuraciones propias.
- Protocolo de evaluación de TTS con métricas held-out, intervalos de confianza pareados y reglas de decisión predefinidas.
- Guía de dimensionado del conjunto de evaluación a partir del umbral de decisión.
- Criterios de aceptación de checkpoints basados en métrica objetivo, no en pérdida de entrenamiento.
- Recomendaciones de smoke test y puertas de protección antes de lanzar entrenamientos largos.
- Notas de reproducibilidad con versiones de software y anclaje de commits.
- No incluye inferencia, tool calling, agentes, visión ni audio generado.

## Casos de uso

- Ajuste fino de un TTS coreano con StyleTTS2: la receta de segunda etapa sirve como punto de partida para quien ya tiene un modelo base y quiere mejorar naturalidad sin reentrenar desde cero.
- Adaptación eficiente con LoRA de VoxCPM2: el YAML de LoRA permite estimar presupuesto de GPU y número de pasos antes de comprometer un clúster H100.
- Control de prosodia en agentes de voz: el entrenador de prosodia documentado en el capítulo de VoxCPM2 es aplicable a productos de atención telefónica donde la entonación afecta a la percepción de calidad.
- Localización de acento en CosyVoice3: la receta de LoRA sobre el LLM con configuración para acento inglés y estilo conversacional coreano sirve para equipos que necesitan un mismo motor con dos registros.
- Diseño de un pipeline de aceptación de modelos TTS: el capítulo de evaluación se puede adoptar tal cual para fijar métricas, semillas y reglas de decisión antes de entrenar.
- Auditoría de experimentos previos: los criterios de "qué congelar decide qué puede cambiar" ayudan a diagnosticar por qué un fine-tuning no corrige un defecto concreto.
- Formación interna de equipos de I+D: el documento sirve como referencia de buenas prácticas en experimentación con TTS sobre hardware de altas prestaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio declara explícitamente que las cifras citadas provienen de registros internos de experimentos y no se re-midieron para el documento, por lo que no se reproducen aquí.

## Requisitos de hardware

- El repositorio no permite inferencia: no hay pesos que cargar ni VRAM estimable para servir el modelo.
- Entorno de entrenamiento documentado: 4 × NVIDIA H100 80 GB.
- Almacenamiento compartido NFS para datasets y checkpoints; no se documenta uso de disco local.
- No se indica compatibilidad con GPU de consumo (RTX 4090, etc.) ni con cuantizaciones GGUF/AWQ/GPTQ.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles, al no existir artefacto de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo de artefacto | Modelos cubiertos | Idiomas | Licencia | Pesos incluidos |
|---|---|---|---|---|---|
| ianai-korean-tts-guide | Guía + recetas YAML | StyleTTS2, VoxCPM2, CosyVoice3 | en, ko | CC BY 4.0 | No |
| Repositorios oficiales de StyleTTS2 | Código + pesos | StyleTTS2 | en (principalmente) | Según repositorio upstream | Sí |
| Repositorios oficiales de CosyVoice3 | Código + pesos | CosyVoice3 | zh, en y otros | Según repositorio upstream | Sí |
| Repositorios oficiales de VoxCPM2 | Código + pesos | VoxCPM2 | Según repositorio upstream | Según repositorio upstream | Sí |

La comparación directa con modelos no es posible porque este repositorio no distribuye un modelo. Frente a las publicaciones oficiales de cada arquitectura, su valor diferencial es la receta coreana y el protocolo de evaluación; su limitación es la ausencia de pesos y de datos.

## Limitaciones y advertencias

- No contiene pesos, datos de entrenamiento, muestras de audio ni código de entrenamiento; los YAML solo listan hiperparámetros.
- Los resultados proceden de los datos y el hardware de IANAI Korea y pueden no transferirse a otros corpus o clústeres.
- Los datos coreanos empleados son corpus de investigación no comerciales; su uso en producción requiere revisar los términos de AI Hub, LibriTTS-R y fuentes equivalentes.
- Las cifras citadas son valores de registros internos no re-medidos para el documento.
- Riesgo de sesgo y alucinación: no aplica directamente al no haber modelo, pero las recetas heredan los sesgos de los corpus de voz utilizados.
- Uso responsable: si se aplican los métodos a voces reales, es necesario obtener consentimiento del hablante e informar a los oyentes de que la voz es sintética.
- La licencia CC BY 4.0 cubre el documento, no los modelos base ni los datasets de terceros.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, sin validación externa conocida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chanwooIANAI/ianai-korean-tts-guide
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Capítulos internos citados en la model card: `01_styletts2.md`, `02_voxcpm2.md`, `03_cosyvoice3.md`, `04_evaluation.md`
- Recetas internas citadas: `recipes/styletts2_stage2.yaml`, `recipes/voxcpm2_lora.yaml`, `recipes/cosyvoice3_llm_lora_kl.yaml`
- Enlaces a papers, blogs, repositorios o demos adicionales: no disponibles en la información proporcionada.
