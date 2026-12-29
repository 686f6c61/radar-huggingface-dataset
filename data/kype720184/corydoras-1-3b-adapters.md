# Kype720184/Corydoras-1-3B-Adapters

## Resumen

Corydoras 1-3B-Adapters es un conjunto de adaptadores publicado por Kype720184 (autor que se identifica como parte de Yukmo) obtenido mediante un ajuste fino corto de SmolLM3-3B, el modelo denso de 3B parametros de Hugging Face. El repositorio no contiene pesos completos, sino los adaptadores resultantes del proceso de entrenamiento, por lo que su uso requiere cargar el modelo base unsloth/SmolLM3-3B y aplicar los adaptadores sobre el.

El modelo se orienta exclusivamente a generacion de texto en ingles y no declara capacidades adicionales, ya que su procedencia es un experimento comunitario de ajuste fino con la libreria TRL y el soporte de Unsloth (la model card menciona explicitamente "unsloth", "smollm3" y "trl" como tags). Su relevancia es limitada: no dispone de descargas ni likes, no publica benchmarks y la model card es minima, remitiendo a un segundo repositorio para obtener mas informacion.

Al tratarse de un derivado de SmolLM3-3B, hereda la arquitectura transformer del modelo base y su ventana de contexto, aunque el autor no documenta cambios arquitectonicos ni datos de entrenamiento. Esta ficha se limita a los datos verificables de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM3-3B; arquitectura detallada no disponible) |
| Parametros totales | No disponible (el modelo base SmolLM3-3B tiene aproximadamente 3.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para este modelo; el modelo base SmolLM3-3B soporta contexto extendido, pero el autor no confirma el valor tras el ajuste |
| Tipos de cuantizacion | No disponible (el repo contiene adaptadores en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Safetensors (adaptadores; tamano del repo 0.1 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura mas alla de que el modelo es un ajuste fino de SmolLM3-3B distribuido como adaptadores (peft/adapters) en formato safetensors. El autor describe el ajuste como "muy corto" y realizado por Kype720184, pero no documenta numero de tokens de entrenamiento, composicion del dataset, hiperparametros (rango LoRA, tasa de aprendizaje, epocas) ni si se aplico RLHF o DPO.

La model card indica que el entrenamiento utilizo TRL y Unsloth, ambos frameworks habituales para ajuste de modelos pequenos con LoRA o QLoRA en GPU consumidoras. No hay informacion sobre innovaciones tecnicas, decodificacion especulativa, atencion lineal ni cambios respecto al modelo base. Dado que se distribuyen solo los adaptadores, el procedimiento de inferencia exige cargar SmolLM3-3B y aplicar los adaptadores sobre el.

## Capacidades

- Generacion de texto en ingles.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue (solo ingles).
- No se documentan capacidades especiales (modo thinking, vision, audio, codigo, matematicas).
- Proce de un ajuste fino corto sobre SmolLM3-3B, por lo que cabe esperar capacidades base diferenciadas pero no verificadas.

## Casos de uso

- Prototipado experimental de ajuste fino: sirve como ejemplo de referencia para investigar como se distribuyen adaptadores TRL/Unsloth sobre SmolLM3-3B y como aplicar LoRA en inferencia con transformers.
- Educacion y aprendizaje: util para personas que quieran estudiar el flujo completo de un finetune comunitario (modelo base, adaptadores, tags y licencia) sin necesidad de GPU grande.
- Experimentos academicos con modelos pequenos: adecuado como punto de partida para comparar el efecto de ajustes finos cortos en tareas de generacion de texto en ingles.
- Pruebas de la libreria TRL: el repositorio puede usarse como caso de prueba para validar la carga de adaptadores y la integracion con text-generation-inference.
- Base para un ajuste posterior propio: los adaptadores pueden servir como initialize-from para nuevos experimentos, siempre que se respete la licencia AGPL-3.0.
- Demostraciones locales con GPU consumidora: al ser un modelo de 3B con adaptadores de 0.1 GB, puede ejecutarse en equipos modestos para tareas de generacion de texto en ingles, aunque sin garantia de calidad documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no publicada por el autor. Como referencia, un modelo denso de 3B en safetensors en fp16 requiere aproximadamente 6-7 GB de VRAM; en 8 bits aproximadamente 3-4 GB; en 4 bits aproximadamente 2-2,5 GB. Al usar adaptadores, hay que cargar el modelo base completo.
- GPU recomendadas: no documentadas. Por tamano, cabe en RTX 4090, RTX 3090, A100 o H100 sin problema de capacidad; tambien en GPUs consumidoras de gama media (RTX 3060 12 GB o superior) en cuantizacion 8 o 4 bits.
- Cabe en GPU consumidora: si, aunque no se han publicado mediciones especificas para este modelo.
- Opciones de despliegue: transformers (formato nativo del repo), text-generation-inference (tag declarado en el repositorio), y, de forma no oficial, herramientas compatibles con SmolLM3-3B como llama.cpp u Ollama previa conversion. No se publican versiones GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Corydoras 1-3B-Adapters | Sobre modelo base 3B | No disponible | No | AGPL-3.0 | Adaptadores en Hugging Face |
| SmolLM3-3B (base) | Aproximadamente 3B | No disponible en la informacion | Si (publicados por Hugging Face) | Apache 2.0 (segun el modelo base; no confirmado en esta ficha) | Hugging Face |
| Otros finetunes comunitarios de SmolLM3-3B | Aproximadamente 3B | Depende del autor | Generalmente no | Variable | Hugging Face |

No se dispone de datos de rendimiento de Corydoras 1 que permitan una comparativa cuantitativa con alternativas; la diferencia principal es que este repositorio contiene solo adaptadores y usa licencia AGPL-3.0, mas restrictiva que la del modelo base.

## Limitaciones y advertencias

- No hay benchmarks publicados: el rendimiento real es desconocido y no puede asumirse superior al modelo base.
- El ajuste se describe como "muy corto", lo que suele implicar cambios limitados en las capacidades y riesgo de sobreajuste a un dataset no documentado.
- Solo soporta ingles; no se documentan capacidades multilingues.
- No se documenta la composicion del dataset de entrenamiento ni sus sesgos; al heredar el modelo base, se heredan tambien sus sesgos y su riesgo de alucinacion.
- El repositorio contiene solo adaptadores (0.1 GB), no pesos completos; su uso requiere descargar SmolLM3-3B y aplicar los adaptadores correctamente.
- Licencia AGPL-3.0: presenta obligaciones de copyleft fuerte, por lo que su uso en productos comerciales o servicios en red debe evaluarse con cuidado legal. No es una licencia trivial para integracion en produccion.
- No se dispone de informacion sobre calidad, latencia ni estabilidad; no se recomienda su uso en produccion sin evaluacion independiente.
- El autor se presenta como un grupo de dos personas de 13 anos en Dorset: el proyecto debe tratarse como experimental y no verificado por terceros.

## Enlaces

- Repositorio de adaptadores: https://huggingface.co/Kype720184/Corydoras-1-3B-Adapters
- Repositorio del modelo principal mencionado: https://huggingface.co/Kype720184/Corydoras-1-3B
- Sitio del autor mencionado en la model card: https://www.yukmo.com
- Modelo base: https://huggingface.co/unsloth/SmolLM3-3B
