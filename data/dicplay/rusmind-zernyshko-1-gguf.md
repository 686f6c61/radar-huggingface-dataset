# DICPlay/RusMind-Zernyshko-1-GGUF

## Resumen

RusMind Zernyshko 1 es un modelo de lenguaje de texto extremadamente compacto desarrollado por DICPlay, entrenado desde cero dentro de la línea rusa RusMind. Con 35,5 millones de parámetros totales, el modelo está diseñado para inferencia completamente offline en hardware muy limitado: el autor afirma haberlo ejecutado en dispositivos como un Nokia N95, un frigorífico inteligente o una tetera.

El modelo emplea una arquitectura transformer de 8 capas con dimensión 512 y una ventana de contexto de 1024 tokens, con formato de diálogo ChatML. Se distribuye en formato GGUF (cuantizaciones F16 y Q8_0) para su uso con llama.cpp, LM Studio y Ollama, y como pesos safetensors en el repositorio base. Solo soporta ruso, por lo que su nicho es el procesamiento de texto en ruso en entornos con recursos mínimos.

Su relevancia actual radica en ser un caso de estudio de "from-scratch" de escala muy pequeña, útil para experimentación, prototipado embebido y despliegue en dispositivos con memoria muy reducida. La licencia personalizada RusMind restrictiva limita su uso comercial sin contrato.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer, 8 capas, dimensión 512 |
| Parámetros totales | 35.463.680 (35,5 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | F16 (72 MB), Q8_0 (39 MB) |
| Idiomas soportados | Ruso (ru) |
| Licencia | RusMind License (DICPlay), licencia propia |
| Formato de pesos | GGUF (F16, Q8_0); safetensors en el repositorio base |
| Formato de diálogo | ChatML |
| Tamaño en disco | ~70 MB (F16), ~39 MB (Q8_0); repo 0,1 GB |

## Arquitectura y entrenamiento

RusMind Zernyshko 1 es un transformer de 8 capas y dimensión 512 con 35,5 millones de parámetros totales. La model card indica explícitamente que el modelo fue entrenado completamente desde cero ("from-scratch"), lo que lo distingue de los ajustes sobre modelos base existentes. No se especifica el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO.

El contexto máximo es de 1024 tokens y el formato de conversación esperado es ChatML. No se documentan innovaciones técnicas adicionales como atención lineal, decodificación especulativa o arquitecturas híbridas; se trata de un transformer estándar de reducidas dimensiones.

## Capacidades

- Generación de texto en ruso, con soporte conversacional básico mediante formato ChatML.
- Razonamiento y código: no se documentan capacidades específicas en la ficha del autor.
- Tool calling / function calling: no documentado.
- Agentes y razonamiento multi-paso: no documentado.
- Multilingüe: no; solo ruso.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución totalmente offline en entornos de bajos recursos gracias al formato GGUF y su tamaño inferior a 100 MB.

## Casos de uso

- Procesamiento de texto en ruso en dispositivos embebidos: el modelo cabe en menos de 100 MB y puede ejecutarse en microcontroladores o dispositivos con memoria muy limitada mediante llama.cpp, muy adecuado para asistentes básicos offline.
- Aplicaciones de chat conversacional elemental en ruso: con formato ChatML y 1024 tokens de contexto, permite mantener diálogos cortos en aplicaciones locales sin conexión.
- Educación y demostración de entrenamiento desde cero: útil como ejemplo didáctico de un pipeline completo de LLM de escala muy pequeña.
- Prototipado rápido de aplicaciones en LM Studio o Ollama: la integración mediante comandos directos (`llama-cli -hf ...`, `ollama run hf.co/...`) permite evaluar el modelo en minutos.
- Pruebas de cuantización y benchmarks de inferencia en hardware marginal: con variantes F16 y Q8_0 permite comparar precisión y velocidad en dispositivos de gama muy baja.
- Evaluación de licencias y gobernanza de modelos: sirve como caso de estudio de licencias propietarias restrictivas en modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 200 MB en F16; ~40-100 MB en Q8_0, según overhead del runtime.
- GPU recomendadas: no requiere GPU; funcionamiento en CPU.
- Compatibilidad con GPU de consumo: sí, cualquier GPU moderna puede ejecutarlo, pero no se prescribe ninguna en concreto.
- Opciones de despliegue: llama.cpp (`llama-cli -hf DICPlay/RusMind-Zernyshko-1-GGUF -cnv`), Ollama (`ollama run hf.co/DICPlay/RusMind-Zernyshko-1-GGUF`), LM Studio (búsqueda "RusMind Zernyshko"), y Transformers con los pesos safetensors del repositorio base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia |
|---|---|---|---|---|
| RusMind Zernyshko 1 | 35,5 M | 1024 | Ruso | RusMind License (restrictiva) |
| RusMind Zernyshko 1.6 | no disponible | no disponible | Ruso | no disponible |
| RusMind Zernyshko 2.0.1 | no disponible | no disponible | Ruso | no disponible |
| Modelos de escala equivalente (p. ej. modelos tiny de <50M) | no disponible en la información proporcionada | no disponible | no disponible | no disponible |

En la información disponible solo se enumeran miembros de la propia familia RusMind sin datos comparativos de parámetros, contexto ni rendimiento; no se aportan referencias a modelos equivalentes de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al ser un modelo entrenado solo en ruso y de escala muy pequeña, es esperable una cobertura limitada de dominios.
- Riesgo de alucinación: elevado para un modelo de 35 M de parámetros; no apto para tareas críticas sin validación humana.
- Contexto muy limitado: 1024 tokens impide conversaciones largas o documentos extensos.
- Idioma: exclusivamente ruso; no soporta castellano ni otros idiomas.
- Licencia restrictiva: uso gratuito solo para fines personales, no comerciales, investigación y evaluación; uso comercial, redistribución y productos derivados requieren contrato escrito con DICPlay. Modelo entregado "tal cual", sin garantías.
- Cualquier uso en producción debería acompañarse de una evaluación propia de calidad por la falta de benchmarks publicados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/DICPlay/RusMind-Zernyshko-1-GGUF
- Repositorio base (safetensors): https://huggingface.co/DICPlay/RusMind-Zernyshko-1
- Versión hermana 1.6: https://huggingface.co/DICPlay/RusMind-Zernyshko-1.6
- Versión 2.0.1: https://huggingface.co/DICPlay/RusMind-Zernyshko-2.0.1
- Otros modelos de la línea: https://huggingface.co/DICPlay/RusMind-Malysh-4.7 · https://huggingface.co/DICPlay/RusMind-Momentum · https://huggingface.co/DICPlay/RusMind-Vspyshka · https://huggingface.co/DICPlay/RusMind-Sokol-4.7 · https://huggingface.co/DICPlay/RusMind-Znanie
- Contacto comercial (Telegram): https://t.me/DanKirillin
- Contacto comercial (MAX): https://max.ru/u/f9LHodD0cOIENg5eShucR-RyhC02ijx-XXjPGcPbjBRy6_KKvmdKIu9tdQU
