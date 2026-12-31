# lenny-ai-data/chsa-triage-qwen3-1.7b

## Resumen

chsa-triage-qwen3-1.7b es un ajuste fino de Qwen3-1.7B-Base desarrollado por lenny-ai-data como prueba de concepto de un agente de apoyo al triaje en urgencias hospitalarias. El proyecto pertenece a un ejercicio de formación de OpenClassrooms y simula un centro hospitalario ficticio (Centre Hospitalier Saint-Aurélien, CHSA). El modelo responde a preguntas médicas y clasifica niveles de urgencia a partir de descripciones clínicas, pero no está destinado a uso clínico real: la propia model card advierte de que subestima urgencias vitales y de que su respuesta varía según cómo se formule la pregunta.

El entrenamiento combina SFT con LoRA sobre 4.250 ejemplos (mitad preguntas de exámenes franceses tipo test, mitad preguntas y respuestas del NIH en inglés) y un ajuste posterior con DPO sobre 2.550 pares de preferencias en inglés valoradas por GPT-4. Ambos adaptadores se fusionan en los pesos publicados. Tiene 1.700 millones de parámetros en bf16, licencia Apache 2.0 y soporte para francés e inglés. Su relevancia es metodológica: sirve como ejemplo reproducible de una cadena completa de ajuste (SFT + DPO con LoRA) sobre un modelo pequeño que puede entrenarse en una única RTX 3090 en menos de una hora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 1.700 millones (1,7B), según model card |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (longitud máxima durante el entrenamiento: 1.024 tokens en SFT y 2.048 en DPO) |
| Tipos de cuantizacion | No disponible en la model card; los pesos se publican en bf16, por lo que son compatibles con cuantizaciones estándar de llama.cpp y vLLM |
| Idiomas soportados | Francés e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado en bf16) y adaptadores LoRA PEFT en el directorio del repositorio |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer denso decoder-only de 1.700 millones de parámetros. Sobre la base se aplica un SFT con LoRA de rango 64, alpha 128 y dropout 0,05 en todas las capas lineales (4.250 ejemplos de entrenamiento, 251 de validación, lr 2e-4, 2 épocas, lote efectivo 16, coseno con 5 % de subida, longitud máxima 1.024 y pérdida calculada solo sobre la respuesta). Después se fusiona el adaptador y se aplica un DPO con LoRA de rango 16, alpha 32 y dropout 0,05 (2.550 pares de preferencia, beta 0,5, lr 2e-5, 1 época, lote efectivo 16, coseno con 10 % de subida, longitud máxima 2.048). El DPO alcanzó una precisión de recompensa del 96 % en validación.

El entrenamiento completo se ejecutó en una NVIDIA RTX 3090 de 24 GB con semilla 42: 19 minutos y 7,1 GB de GPU para el SFT, y 22 minutos y 5,1 GB de GPU para el DPO. La grilla de búsqueda de hiperparámetros (4 configuraciones de SFT y 3 de DPO) consumió unas 2 h 20 de GPU. Una particularidad técnica documentada: en Qwen3-1.7B-Base los embeddings de `<|im_start|>` y `<|im_end|>` no fueron entrenados y LoRA no los modifica, por lo que las respuestas del asistente terminan con `<|endoftext|>` mientras que esas etiquetas solo delimitan los mensajes de entrada. El chat template es un gabarito ChatML propio del proyecto.

## Capacidades

- Generación de texto en francés e inglés, con respuestas argumentadas a preguntas médicas abiertas.
- Respuesta a preguntas tipo test (QCM) médicas devolviendo únicamente la letra y el texto de la opción correcta.
- Clasificación de nivel de urgencia en tres categorías (máxima, moderada, diferida) a partir de descripciones clínicas.
- Razonamiento breve y justificación de la clasificación de urgencia.
- Seguimiento de una consigna de sistema que fija el formato de salida (QCM frente a pregunta abierta).
- No hay soporte documentado de tool calling, function calling, agentes, visión ni audio.
- No hay modo de razonamiento extendido documentado; la model card no menciona etiquetas think.

## Casos de uso

- Demostrador formativo de agente de triaje: el modelo actúa como componente de un agente que recibe casos clínicos descritos por personal sanitario, impone el formato de salida y aplica reglas de seguridad externas (signos de gravedad, duda → nivel superior). El sanitario conserva la decisión.
- Ejercicio reproducible de ajuste fino con LoRA + DPO: sirve como plantilla para proyectos que necesiten entrenar y fusionar adaptadores sobre un modelo de 1,7B en una GPU de consumo en menos de una hora.
- Evaluación de QCM médicos en francés: el modelo responde a preguntas de exámenes de medicina devolviendo la opción correcta en formato corto, útil como banco de pruebas de pipelines de evaluación.
- Asistente de primera línea en entornos de simulación clínica: permite entrenar a estudiantes con casos sintéticos donde las respuestas quedan siempre bajo revisión humana.
- Punto de partida para ajustes sectoriales: al ser Apache 2.0 y de tamaño reducido, puede reajustarse con datos de dominio (enfermería, farmacia, documentación clínica) con coste de cómputo bajo.
- Prototipado rápido con vLLM o transformers: el repositorio incluye chat template y token de fin configurados, lo que permite levantar el servicio con `vllm serve` sin ajustes adicionales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 500 QCM de casos clínicos (exámenes franceses de medicina, MediQAl), en generación greedy:

| Modelo | QCM legibles | QCM exactos | QCM de respuesta única | Perplejidad | Preferencia de expertos |
|---|---|---|---|---|---|
| Qwen3-1.7B-Base | 22,8 % | 1,0 % | 0,9 % | 4,93 | 30,2 % |
| SFT | 100 % | 12,2 % | 16,4 % | 3,54 | 33,3 % |
| SFT + DPO (este modelo) | 100 % | 11,8 % | 16,1 % | 3,54 | 34,6 % |

El DPO no mejora la precisión en QCM (baja muy ligeramente de 12,2 % a 11,8 %) pero aumenta la preferencia de expertos del 33,3 % al 34,6 %. El salto principal en legibilidad y perplejidad lo produce el SFT. No hay datos publicados de MMLU, HumanEval, GSM8K ni de evaluación sobre casos de triaje reales.

## Requisitos de hardware

- Inferencia en bf16: aproximadamente 3,4 GB solo para pesos; con caché KV y overhead, entre 4 y 5 GB de VRAM.
- Inferencia cuantizada (p. ej. Q4_K_M): en torno a 1,2 GB de pesos; cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Entrenamiento: la model card reporta 7,1 GB de GPU para el SFT y 5,1 GB para el DPO en una RTX 3090 de 24 GB con bf16.
- GPU recomendadas: cualquier GPU con al menos 8 GB (RTX 3060/4060) para inferencia; RTX 3090 o superior para reproducir el ajuste fino completo.
- Opciones de despliegue: transformers (ejemplo en la model card), vLLM (`vllm serve lenny-ai-data/chsa-triage-qwen3-1.7b`), llama.cpp/Ollama mediante conversión a GGUF y TGI (el tag del repositorio incluye text-generation-inference y endpoints_compatible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en QCM médico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chsa-triage-qwen3-1.7b | 1,7B | No disponible | 11,8 % exactos, 100 % legibles | Apache 2.0 | Hugging Face (lenny-ai-data) |
| Qwen3-1.7B-Base | 1,7B | No disponible en la información proporcionada | 1,0 % exactos, 22,8 % legibles | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-1.7B ajustado solo con SFT | 1,7B | No disponible | 12,2 % exactos, 100 % legibles | Apache 2.0 | Adaptador no publicado por separado |
| Otros modelos médicos de ~2B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa significativa es interna al propio proyecto: el SFT aporta casi todo el rendimiento medible y el DPO solo mejora la preferencia subjetiva de expertos en 1,3 puntos porcentuales. No se dispone de datos que permitan comparar con otros modelos médicos publicados.

## Limitaciones y advertencias

- El modelo subestima urgencias vitales y su respuesta depende de cómo se formule la pregunta; la model card lo prohíbe expresamente para triaje o diagnóstico sin supervisión humana.
- No es un dispositivo médico y queda fuera de su alcance el uso clínico real y el consejo médico al público.
- Los datos de entrenamiento son extractos anonimizados de cuatro conjuntos médicos públicos y no contienen ningún dato de triaje real, por lo que el modelo no ha visto casos de urgencias auténticos.
- La mitad del entrenamiento SFT son QCM y la otra mitad preguntas del NIH en inglés; el DPO se entrenó únicamente con pares en inglés, lo que puede desequilibrar el comportamiento en francés.
- Precisión baja en QCM: solo el 11,8 % de respuestas exactas, lo que indica que el modelo sigue siendo poco fiable como solucionador de preguntas médicas.
- Riesgo de alucinación clínica inherente a un modelo de 1,7B; cualquier salida debe validarse mediante reglas de seguridad y revisión humana.
- La model card no documenta sesgos específicos, pero el sesgo de los corpus de exámenes franceses y del NIH condiciona la cobertura de poblaciones y patologías.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias sanitarias de la model card deben respetarse para no presentar el modelo como herramienta clínica.
- Las etiquetas `<|im_start|>` y `<|im_end|>` no delimitan correctamente las respuestas generadas (terminan en `<|endoftext|>`), lo que requiere revisar el parsing en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lenny-ai-data/chsa-triage-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset de entrenamiento (repositorio privado): https://huggingface.co/datasets/lenny-ai-data/chsa-triage-medical-bilingue
- Proyecto de formación de referencia: OpenClassrooms (sin URL directa en la model card)
