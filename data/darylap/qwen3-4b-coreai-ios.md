# darylap/Qwen3-4B-coreai-ios

## Resumen

Qwen3-4B-coreai-ios es una exportación del modelo Qwen3-4B de Alibaba Qwen para su ejecución en dispositivos iOS mediante Core AI, el framework de inferencia en dispositivo de Apple. Lo publica el usuario darylap y no se trata de un modelo nuevo: es una conversión de representación y cuantización del checkpoint original de Qwen3-4B (revisión `1cfa9a7208912126459214e8b04321603b3df60c`), pensada para integrarse en Sovalo, un asistente de IA privado que se ejecuta en Mac, iPhone y iPad sin depender de la nube.

El modelo base es un transformer denso de 4.000 millones de parámetros con capacidades de generación de texto y razonamiento, distribuido bajo licencia Apache 2.0. La exportación fija el contexto en 8.192 tokens y aplica una cuantización mixta de 4 y 8 bits mediante el preset `qwen3_4b_mixed_4bit_8bit` de las herramientas de Apple. El artefacto resultante ocupa 2,5 GB en el repositorio y se distribuye como fichero `.aimodel`, no como pesos de Transformers ni de MLX.

Su relevancia es acotada pero concreta: demuestra un flujo de trabajo reproducible (documentado en `EXPORT.md`) para llevar un modelo de 4B a inferencia local en el ecosistema Apple con una ventana de contexto útil para asistentes personales. No obstante, requiere Core AI sobre iOS 27 o posterior y el rendimiento real depende de la verificación en cada dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (fijada en la exportacion) |
| Tipos de cuantizacion | Mixta 4 bits / 8 bits (preset `qwen3_4b_mixed_4bit_8bit`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aimodel` (Core AI de Apple); no es Transformers ni MLX |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B, un transformer denso de 4.000 millones de parámetros desarrollado por el equipo Qwen de Alibaba. La model card de esta exportación no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de alineación (RLHF/DPO) del modelo original; esa información corresponde a la model card upstream de Qwen3-4B, a la que remite el autor.

La innovación de esta ficha no está en el entrenamiento, sino en el proceso de exportación. Se ha utilizado Apple coreai-models (commit `e7b24da85ea64a77d26324d7ce9607de9b955f57`) para convertir el checkpoint original a un artefacto `.aimodel` compatible con Core AI, aplicando cuantización mixta de 4 y 8 bits y recortando la ventana de contexto a 8.192 tokens. La exportación conserva el tokenizer y la plantilla de chat originales de Qwen3, lo que preserva el formato de conversación del modelo base. El repositorio incluye metadatos de exportación y el comando exacto de reproducción en `EXPORT.md`.

## Capacidades

- Generación de texto en modo conversacional, con la plantilla de chat original de Qwen3.
- Razonamiento y resolución de problemas de complejidad media, heredados del modelo base de 4B.
- Generación de código y tareas de matemáticas básicas e intermedias (capacidades del modelo base; no verificadas específicamente en esta exportación).
- Soporte multilingüe: no confirmado en la información disponible para esta exportación.
- Tool calling y function calling: no documentado en esta exportación.
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta exportación.
- Ejecución completamente local en dispositivo, sin envío de datos a servidores externos.
- No incluye visión, audio ni otras modalidades según la información disponible.

## Casos de uso

- Asistente personal privado en iPhone e iPad: es el caso de uso declarado por el autor (Sovalo). El modelo se ejecuta en el dispositivo, de modo que las conversaciones no salen del terminal, lo que encaja con escenarios de privacidad estricta.
- Autocompletado y redacción en apps de notas o correo: con 8.192 tokens de contexto se pueden procesar hilos de correo o documentos de varias páginas y generar borradores o resúmenes dentro de la propia app.
- Chatbot integrado en aplicaciones iOS sin backend: al distribuirse como artefacto Core AI, un desarrollador puede empaquetarlo en una app y ofrecer generación de texto sin costes de inferencia en servidor ni dependencia de red.
- Procesamiento de documentos sensibles en Mac: contratos, informes médicos o datos personales que no deben salir del equipo pueden resumirse o consultarse localmente con el modelo.
- Soporte en escenarios sin conectividad: uso en campo, aviación o entornos con red restringida donde un asistente de texto local sigue siendo útil.
- Prototipado de funciones de IA en el ecosistema Apple: sirve como referencia para equipos que quieran evaluar el pipeline de exportación de coreai-models antes de adoptarlo con modelos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el rendimiento en tiempo de ejecución y los niveles de dispositivo soportados quedan sujetos a verificación en cada dispositivo, y que el tamaño de los ficheros exportados no determina el requisito de memoria en ejecución.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 2,5 GB, pero el autor advierte que el tamaño de los ficheros no equivale al requisito de memoria en tiempo de ejecución; no disponible una cifra verificada.
- Plataforma obligatoria: Core AI sobre iOS 27 o posterior; también se menciona ejecución en Mac.
- GPU recomendadas: no aplica en el sentido habitual; la inferencia se realiza en el hardware Apple (Neural Engine/GPU integrada) del dispositivo.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no aplica, al no ser un formato para CUDA.
- Opciones de despliegue: exclusivamente el runtime Core AI de Apple; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; pendientes de verificación por dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-coreai-ios | 4.000 M | 8.192 | `.aimodel` (Core AI) | Apache 2.0 | Hugging Face, requiere iOS 27+ |
| Qwen/Qwen3-4B (original) | 4.000 M | no disponible en esta ficha | safetensors | Apache 2.0 | Hugging Face |
| Exportaciones MLX de Qwen3-4B | 4.000 M | variable según conversion | MLX | Apache 2.0 | Hugging Face (comunidad) |

La comparación relevante es con el checkpoint original y con otras conversiones para el ecosistema Apple: esta exportación sacrifica contexto (8.192 tokens) y portabilidad a cambio de ejecución nativa vía Core AI. No se dispone de datos de rendimiento comparado entre estas variantes.

## Limitaciones y advertencias

- No es un modelo nuevo: hereda los sesgos y el riesgo de alucinación del Qwen3-4B original, que no se han evaluado específicamente en esta exportación.
- La cuantización mixta de 4/8 bits puede degradar la calidad respecto al checkpoint en precisión completa; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Contexto limitado a 8.192 tokens, inferior al que puede ofrecer el modelo base en otras configuraciones.
- Idiomas soportados no documentados en esta exportación.
- Dependencia de plataforma: requiere Core AI sobre iOS 27 o posterior; no es utilizable en Linux, Windows ni Android, ni con runtimes estándar de inferencia.
- El autor advierte que el rendimiento y los dispositivos soportados no están verificados y que el tamaño de los ficheros no implica que un dispositivo concreto pueda ejecutarlo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y las condiciones del modelo base Qwen3-4B antes de redistribuirlo en un producto.
- Repositorio con muy poca adopción (14 descargas, 0 likes) y sin evaluación independiente; tratarlo como artefacto experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darylap/Qwen3-4B-coreai-ios
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Herramientas Apple coreai-models: https://github.com/apple/coreai-models/tree/e7b24da85ea64a77d26324d7ce9607de9b955f57
