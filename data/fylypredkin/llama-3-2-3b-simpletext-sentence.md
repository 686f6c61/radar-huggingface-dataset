# fylypredkin/Llama-3.2-3B-SimpleText-Sentence

## Resumen

Llama-3.2-3B-SimpleText-Sentence es un adaptador LoRA de simplificación de texto biomédico a nivel de frase, desarrollado por el usuario fylypredkin en el marco del proyecto universitario SPJ-SimpleText, vinculado a la tarea CLEF SimpleText 2026. No se trata de un modelo independiente, sino de un conjunto de pesos PEFT que se aplican sobre el modelo base meta-llama/Llama-3.2-3B-Instruct (revisión 0cb88a4f764b7a12671c53f0838cd831a0843b95) para transformar frases de literatura científica biomédica en lenguaje llano.

El modelo aborda un problema concreto: la brecha entre el lenguaje técnico de los artículos médicos y la comprensión del público general. Para ello se ha afinado sobre el corpus Cochrane-auto, que empareja textos científicos con sus versiones en lenguaje simplificado. El adaptador opera a nivel de frase, con un límite de 512 tokens de entrada y 128 de salida, y está pensado para integrarse en flujos de simplificación automática dentro del dominio biomédico.

La relevancia actual del modelo es limitada y acotada a investigación: cuenta con cero descargas y cero likes en el momento de la ficha, su licencia hereda las restricciones de Llama 3.2 y su uso está declarado explícitamente para investigación y educación, no para consejo médico. Es un artefacto de proyecto académico, no un modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Llama 3.2 3B Instruct) |
| Parámetros totales | no disponible (adaptador; el base es de 3B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrada, 128 tokens de salida (límites de entrenamiento) |
| Tipos de cuantización | no disponible (pesos del adaptador en safetensors; cuantización del base no especificada) |
| Idiomas soportados | inglés (en) |
| Licencia | llama3.2 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 16 |
| LoRA alpha | 32 |
| LoRA dropout | 0.05 |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador emplea LoRA sobre Llama 3.2 3B Instruct, un transformer decoder-only con atención causal estándar. El ajuste fino se realizó con rango 16, alpha 32 y dropout 0,05, sobre un dataset de 11.510 muestras de entrenamiento, 1.697 de validación y 1.512 de test, extraído del corpus Cochrane-auto (textos científicos biomédicos con sus correspondientes versiones en lenguaje llano). La configuración de entrenamiento indica 3 épocas, learning rate 2e-4, batch size 1 con acumulación de gradientes de 4 (batch efectivo 4), semilla 42 y selección del mejor checkpoint por pérdida de validación en el paso 5756. Los límites de 512 tokens de entrada y 128 de salida condicionan el alcance: el adaptador está diseñado para simplificar frases, no documentos completos.

No se especifica en la información disponible si hubo RLHF, DPO u otras fases de alineamiento adicionales más allá del ajuste supervisado con LoRA. Tampoco se detalla la composición exacta del dataset más allá de su origen en Cochrane-auto ni el número total de tokens de entrenamiento.

## Capacidades

- Simplificación de texto biomédico a nivel de frase: transforma oraciones técnicas en lenguaje llano.
- Generación de texto conversacional, heredada del modelo base Llama 3.2 3B Instruct.
- Dominio especializado en literatura científica biomédica (corpus Cochrane).
- Soporte de tool calling y function calling: no documentado para este adaptador (el base lo soporta parcialmente, pero el afinamiento no lo menciona).
- Capacidades de agente y razonamiento multi-paso: no documentadas; el adaptador está orientado a una tarea única.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Simplificación de resúmenes de revisiones sistemáticas: el adaptador convierte frases de abstracts Cochrane en lenguaje comprensible para pacientes, respetando el límite de 128 tokens de salida por frase.
- Generación de material divulgativo sanitario: a partir de fragmentos de guías clínicas, se obtienen versiones simplificadas que un editor humano revisa antes de publicar.
- Investigación en procesamiento de lenguaje biomédico: sirve como línea base reproducible para experimentos de simplificación de texto en el contexto de CLEF SimpleText 2026.
- Evaluación comparativa de técnicas de simplificación: al ser un adaptador LoRA ligero (0,1 GB), permite entrenar y comparar variantes con bajo coste computacional.
- Preprocesado en pipelines de accesibilidad: integrado en un sistema mayor que simplifique prospectos o informes médicos para lectores con baja alfabetización sanitaria.
- Docencia y experimentación académica: el repositorio del proyecto incluye un script interactivo (`interactive.py`) que requiere GPU CUDA, adecuado para prácticas universitarias sobre ajuste fino con PEFT.

## Benchmarks y rendimiento

Evaluación sobre el split de test del proyecto (escala 0–100, implementación propia del proyecto):

| Métrica | Puntuación |
|---|---:|
| SARI | 17,20 |
| BLEU | 23,47 |
| BERTScore F1 | 56,70 |

No se han publicado comparaciones con otros modelos de simplificación en la información disponible. Los valores de SARI son moderados y deben interpretarse con cautela: la propia model card advierte que la evaluación a nivel de frase incluye referencias y predicciones vacías.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador LoRA añade una sobrecarga mínima sobre el modelo base de 3B (aproximadamente 6–7 GB en FP16 para el base, menos en cuantización de 4 bits).
- GPU recomendadas: el script del proyecto exige CUDA; una GPU consumer con 8 GB o más debería bastar para el base en cuantización, aunque no se documenta oficialmente.
- Cabe en GPU consumer: probablemente sí (RTX 3060/4060 con 8 GB en 4 bits), aunque no está confirmado en la documentación.
- Opciones de despliegue: el proyecto proporciona su propio script (`interactive.py`) con formato de prompt específico; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-SimpleText-Sentence | Adaptador sobre 3B | 512/128 tokens | Simplificación biomédica (LoRA) | llama3.2 | Hugging Face (0 descargas) |
| Meta Llama 3.2 3B Instruct | 3B | 128K tokens | Instrucciones generales | llama3.2 | Hugging Face (gated) |
| Modelos de simplificación tipo MUSS / ACCESS | no disponible | no disponible | Simplificación de texto | variables | Repositorios académicos |

No se dispone de datos de benchmarks comparativos directos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo puede copiar la entrada de forma literal sin simplificarla, o no eliminar frases innecesarias.
- El texto generado puede retener terminología compleja o contener inexactitudes factuales.
- La evaluación a nivel de frase incluye referencias y predicciones vacías, lo que puede distorsionar las métricas.
- Uso previsto exclusivamente para investigación y educación; las salidas requieren verificación humana y no constituyen consejo médico.
- Licencia llama3.2 heredada del base: restricciones de uso comercial y obligación de cumplir los términos de Meta.
- Solo inglés; no soporta castellano ni otros idiomas.
- Ventana de contexto limitada a 512 tokens de entrada y 128 de salida, insuficiente para documentos completos.
- Cero descargas y cero likes: sin validación por parte de la comunidad.
- El acceso al modelo base requiere aceptar la licencia gated de Meta.

## Enlaces

- Hugging Face: https://huggingface.co/fylypredkin/Llama-3.2-3B-SimpleText-Sentence
- Repositorio del proyecto: https://github.com/ubejtemena/SPJ-SimpleText
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- CLEF SimpleText 2026: no disponible en la información proporcionada.
