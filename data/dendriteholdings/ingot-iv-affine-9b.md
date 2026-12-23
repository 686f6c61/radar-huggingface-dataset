# dendriteholdings/Ingot-IV-Affine-9B

## Resumen

Ingot-IV-Affine-9B es un modelo de lenguaje de tipo base (no instruct) publicado por dendriteholdings como espejo público de una cuantización ganadora en Ingot, un subnet de Bittensor en el que los mineros cuantizan un modelo profesor fijo y el validador premia la copia que permanece más cerca de él. El modelo deriva de dendriteholdings/Affine-9B-head y se distribuye en formato GGUF con el layout y el tokenizador de Ingot-genesis-Affine-9B-4GB, con 8.953.803.264 parámetros totales y un repositorio de 4,1 GB.

Su relevancia es doble: por un lado, documenta un caso real de cuantización competitiva evaluada con divergencia KL frente al profesor en BF16 (0,10441 frente a 0,10887 del modelo que superó); por otro, es un ejemplo de artefacto que requiere un fork específico de llama.cpp (DendriteLabs/llama.cpp, commit 40e2018) y no funciona con llama.cpp estándar. La licencia y los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Affine-9B-head; no se detalla en la model card) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizacion ganadora del subnet Ingot; nivel de bits no disponible) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (archivo Ingot-IV-Affine-9B.gguf) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo base Affine-9B-head (tipo de transformer, atención, normalización, etc.). Lo que sí se documenta es el proceso de obtención: el modelo es la cuantización subida por el minero con hotkey 5FWx5fZge3M1b3SeKy3WjuxNVq48ZPxsw3G7QBcv9LwTdgM2 (uid 4), coronada a partir de la submission 42a5bffc-4b22-4d4a-beb4-954ba1e9d056 en el subnet Ingot de Bittensor. Los pesos son exactamente los subidos por el minero, sin modificaciones por parte de dendriteholdings.

La métrica de selección es la divergencia KL por token de respuesta entre el profesor en BF16 y el modelo cuantizado, promediada sobre los dominios ponderados por su cuota de muestras. El modelo ganador obtuvo KL 0,10441 frente a 0,10887 del "king" al que superó en la misma evaluación. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que el modelo es una cuantización de un base model y no un modelo entrenado desde cero en esta publicación.

## Capacidades

- Generación de texto en modo conversacional (tag `conversational` en el Hub), aunque el modelo es de tipo base y no se documenta un ajuste instruct.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecución mediante llama-server del fork de DendriteLabs de llama.cpp, con soporte de plantilla Jinja (`--jinja`).
- No se documentan capacidades específicas de razonamiento, código, matemáticas, visión, tool calling, agentes o modo de pensamiento (etiquetas think) en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de técnicas de cuantización: el modelo sirve como referencia empírica de una cuantización de 9B que mantiene una KL de 0,10441 frente al profesor BF16, útil para comparar métodos de compresión en pipelines de investigación.
- Reproducción de experimentos de subnet Bittensor: permite replicar la evaluación de Ingot con el commit exacto de llama.cpp (40e2018) y verificar las métricas publicadas.
- Inferencia local en GPU de consumo: con 4,1 GB de pesos GGUF y 9B parámetros, el modelo cabe en GPUs de 8-16 GB de VRAM siempre que se use el fork compatible de llama.cpp.
- Servidor de generación de texto autoalojado: mediante `llama-server` con `-ngl 99 -fa on --jinja` se puede exponer una API compatible con endpoints para pruebas internas.
- Estudio de fidelidad de tokenizadores y layouts GGUF: al compartir layout y tokenizador con Ingot-genesis-Affine-9B-4GB, facilita comparaciones controladas entre cuantizaciones del mismo linaje.
- Base para ajuste fino posterior: al ser un modelo base de 9B en GGUF, puede servir como punto de partida para experimentos de adaptación (requiere convertir a safetensors u otro formato, no disponible en el repo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento documentado es la divergencia KL frente al profesor:

| Metrica | Ingot-IV-Affine-9B | King superado |
|---|---|---|
| KL(teacher ‖ model) por token de respuesta | 0,10441 | 0,10887 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-6 GB para los pesos GGUF de 4,1 GB, más overhead de contexto KV (no disponible el tamaño de contexto).
- GPU recomendadas: no se especifican; por tamaño, cabría en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM, sujeto al tamaño de contexto configurado.
- Opciones de despliegue: exclusivamente el fork DendriteLabs/llama.cpp en el commit 40e2018879d328e41cb0695ecaa862755172612c; llama.cpp estándar no lo ejecuta. No se documenta soporte en vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ingot-IV-Affine-9B | 8,95B | no disponible | KL 0,10441 vs profesor | no disponible | GGUF en HF, requiere fork de llama.cpp |
| Ingot-genesis-Affine-9B-4GB | no disponible | no disponible | no disponible | no disponible | GGUF en HF (mismo layout y tokenizador) |
| Affine-9B-head (modelo base) | no disponible | no disponible | no disponible | no disponible | HF (modelo base declarado) |

No se dispone de datos suficientes para comparar con modelos de 9B de otras familias (Llama, Qwen, Mistral) en parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Licencia no declarada: no hay información sobre permisos de uso comercial; debe consultarse con el autor antes de usarlo en producción.
- Es un modelo base, no ajustado para instrucciones; el comportamiento conversacional no está garantizado pese al tag `conversational`.
- Requiere un fork específico de llama.cpp (DendriteLabs, commit 40e2018); llama.cpp estándar falla al cargarlo, lo que limita la portabilidad y el soporte a largo plazo.
- No se documentan sesgos, idiomas soportados ni longitud de contexto, lo que impide evaluar riesgos de alucinación o sesgo de forma rigurosa.
- Los pesos son una cuantización de un modelo de terceros; la fidelidad al profesor está medida solo con KL en el eval del subnet, no con benchmarks generales.
- El modelo está vinculado a un subnet de Bittensor; su mantenimiento y actualizaciones dependen de esa comunidad y del autor del espejo.

## Enlaces

- Hugging Face: https://huggingface.co/dendriteholdings/Ingot-IV-Affine-9B
- Modelo base: https://huggingface.co/dendriteholdings/Affine-9B-head
- Modelo de referencia de layout y tokenizador: https://huggingface.co/dendriteholdings/Ingot-genesis-Affine-9B-4GB
- Fork de llama.cpp: https://github.com/DendriteLabs/llama.cpp
- Commit de evaluación: https://github.com/DendriteLabs/llama.cpp/commit/40e2018879d328e41cb0695ecaa862755172612c
