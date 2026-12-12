# minusgato/Minus-Qwen4-0.8B-GGUF

## Resumen

Minus-Qwen4-0.8B-GGUF es la distribución en formato GGUF del modelo experimental Minus-Qwen4-0.8B, desarrollado por el usuario minusgato. Se trata de una conversión del modelo Qwen3.5-0.8B a una arquitectura denominada "Qwen4", realizada como parte del desarrollo de Minus, un agente de IA con forma de gato negro antropomórfico que conversa en portugués y utiliza herramientas. El modelo cuenta con 808.643.904 parámetros y está pensado para ejecutarse localmente en hardware modesto.

El propio autor advierte de forma explícita que el modelo no está listo para uso real: inventa hechos, entra en bucles repetitivos y comete errores de código con frecuencia. Se publica únicamente como registro del trabajo en curso, no como una herramienta utilizable en producción, investigación o toma de decisiones.

La relevancia de esta ficha es, por tanto, documental: permite entender el estado de un experimento de destilación y conversión de arquitectura sobre una base Qwen de 0,8B, así como las limitaciones prácticas de publicar artefactos GGUF derivados de modelos base pequeños y no alineados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (conversión experimental a arquitectura "Qwen4" desde Qwen3.5-0.8B) |
| Parametros totales | 808.643.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (876 MB) y Q4_K_M (584 MB) |
| Idiomas soportados | Portugués (pt) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 1,5 GB); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer denso de aproximadamente 0,8 mil millones de parámetros, y se ha convertido a una arquitectura que el autor denomina "Qwen4". La model card describe el proceso como una "conversión experimental" y etiqueta el resultado como destilación, aunque no se especifican detalles sobre el dataset de destilación, el número de tokens utilizados, la composición de los datos ni si hubo fases de RLHF o DPO.

No se documentan innovaciones técnicas concretas (decodificación especulativa, atención lineal, mezcla de expertos u otras). La información disponible se limita a indicar que los pesos fueron modificados respecto al modelo base y que la conversión GGUF requiere una versión reciente de llama.cpp con soporte para Qwen4.

## Capacidades

- Generación de texto conversacional en portugués e inglés.
- Conversión a formato GGUF para inferencia local con llama.cpp.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- Uso previsto como "cerebro" de un agente conversacional con herramientas (según la descripción del proyecto Minus).
- No se documentan capacidades fiables de razonamiento, código, matemáticas ni visión; el autor indica que falla casi siempre en código.
- No se documenta soporte verificado de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking mode), audio ni otras capacidades especiales.

## Casos de uso

- Registro de experimentos de conversión de arquitectura: el modelo sirve como artefacto de referencia para estudiar cómo se transforma un Qwen3.5-0.8B a la arquitectura "Qwen4" y cómo se empaqueta en GGUF. Adecuado por su carácter documental, no por su calidad.
- Pruebas de compatibilidad de llama.cpp: permite verificar que una build reciente de llama.cpp carga y genera texto con modelos etiquetados como Qwen4, usando los ficheros Q8_0 y Q4_K_M.
- Evaluación de pipelines de cuantización: al ofrecer dos niveles (Q8_0 y Q4_K_M) del mismo modelo, sirve para comparar el comportamiento de ambas cuantizaciones, aunque el autor no haya medido la pérdida de calidad.
- Prototipado de agentes conversacionales en portugués: el modelo puede integrarse en un esqueleto de agente local para probar la plomería (carga, prompts, herramientas), sin esperar respuestas fiables.
- Docencia y divulgación: útil como ejemplo de modelo experimental mal etiquetado o de los riesgos de publicar artefactos no validados, ilustrando buenas prácticas de model cards con avisos explícitos.
- Pruebas de robustez frente a alucinación y bucles repetitivos: dado que el autor documenta ambos fallos, el modelo puede emplearse como caso de estudio en evaluación de patologías de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una imagen de radar comparando Minus-Qwen4-0.8B, Qwen3.5-0.8B, DeepSeek-V4.1-Flash y Qwen4-35B-A3B, medida sobre el modelo en bf16 y no sobre los ficheros GGUF, pero no se aportan cifras numéricas en el texto disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para Q4_K_M (584 MB de pesos) y en torno a 1 GB para Q8_0 (876 MB), más overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; también es viable en CPU.
- Cabe en GPU consumer: sí, en tarjetas de gama baja (GTX 1050 Ti, RTX 3050, iGPU con memoria compartida) y en sistemas con poca RAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) con soporte reciente para Qwen4; Ollama y otros runners basados en llama.cpp podrían funcionar si su versión subyacente lo soporta, aunque no está verificado.
- Latencia y throughput: no disponibles. El tamaño reducido sugiere latencias bajas, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Minus-Qwen4-0.8B-GGUF | 808.643.904 | no disponible | Apache 2.0 | Experimental, no apto para uso |
| Qwen3.5-0.8B (base) | ~0,8B | no disponible | Apache 2.0 | Modelo base publicado por Qwen |
| Qwen4-35B-A3B (mencionado) | 35B totales (MoE) | no disponible | no disponible | Referencia comparativa citada en la model card |
| DeepSeek-V4.1-Flash (mencionado) | no disponible | no disponible | no disponible | Referencia comparativa citada en la model card |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no debe usarse: "Do not use this model". No es apto para producción, estudio, decisiones ni consejos.
- Alucinación de hechos documentada por el autor.
- Tendencia a bucles repetitivos en la generación.
- Errores frecuentes en código, según la model card.
- Idiomas limitados a portugués e inglés; no se documenta soporte de castellano.
- Longitud de contexto no especificada, lo que impide planificar usos con ventanas largas.
- La pérdida de calidad por cuantización no ha sido medida.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y los fallos documentados desaconsejan cualquier despliegue real.
- Requiere una versión reciente de llama.cpp con soporte para Qwen4; versiones antiguas pueden no cargar los ficheros.
- El modelo base y la conversión carecen de documentación sobre datos de entrenamiento, sesgos o alineación.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/minusgato/Minus-Qwen4-0.8B-GGUF
- Modelo base: https://huggingface.co/minusgato/Minus-Qwen4-0.8B
- Modelo original Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia Apache 2.0 del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- llama.cpp (runtime recomendado): https://github.com/ggerganov/llama.cpp
