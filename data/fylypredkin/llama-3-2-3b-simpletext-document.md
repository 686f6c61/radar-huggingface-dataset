# fylypredkin/Llama-3.2-3B-SimpleText-Document

## Resumen

Llama-3.2-3B-SimpleText-Document es un adaptador LoRA para simplificación de texto biomédico a nivel de documento, construido sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Lo desarrolla el autor fylypredkin en el marco del proyecto universitario SPJ-SimpleText, vinculado a la competición CLEF SimpleText 2026. El repositorio contiene únicamente los pesos del adaptador PEFT (0,1 GB), no un modelo autónomo: requiere descargar el modelo base y cargar el adaptador encima.

El problema que aborda es la reescritura de textos científicos biomédicos (procedentes del corpus Cochrane-auto) en lenguaje llano, preservando el contenido informativo pero reduciendo la complejidad léxica y sintáctica. Es un caso de uso acotado y de nicho, orientado a investigación y educación, no a producción generalista.

La relevancia es limitada: se trata de un adaptador con cero descargas y cero likes en el momento de la ficha, sin benchmarks comparativos frente a alternativas, y con una evaluación interna sobre un split propio. Su interés reside en el dominio (simplificación biomédica documental) y en servir como referencia reproducible para la tarea SimpleText.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptador LoRA |
| Parametros totales | No disponible (modelo base: 3B; el adaptador LoRA añade un subconjunto no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens de entrada y 256 tokens de salida (límites de entrenamiento); el contexto nativo del base es mayor, pero no se documenta aquí |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | llama3.2 (sujeta a los términos del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el base en safetensors |
| Libreria | peft |
| Tamano del repo | 0,1 GB |
| Metodo de ajuste | LoRA (rank 16, alpha 32, dropout 0,05) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-3.2-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros. El ajuste es LoRA con rank 16, alpha 32 y dropout 0,05, entrenado durante 3 épocas configuradas con learning rate 2e-4, batch size 1 y acumulación de gradientes 4 (batch efectivo 4), semilla 42. El checkpoint seleccionado por pérdida de validación corresponde al paso 992. Los límites de tokens son 1024 para entrada y 256 para salida.

Los datos provienen del corpus Cochrane-auto de textos científicos biomédicos con sus correspondientes versiones en lenguaje llano. El split de entrenamiento tiene 3967 muestras, el de validación 500 y el de test 502. No se documenta el número total de tokens vistos, la composición detallada del dataset ni si hubo etapas de RLHF o DPO posteriores al ajuste supervisado. Tampoco se describe ninguna innovación técnica más allá del propio ajuste LoRA.

## Capacidades

- Simplificación de texto biomédico a nivel de documento: reescribe pasajes científicos en lenguaje llano.
- Generación de texto conversacional, heredada del modelo base Instruct.
- Especialización en el dominio Cochrane-auto (revisiones sistemáticas y resúmenes científicos).
- Formato de prompt específico del proyecto SPJ-SimpleText, implementado en el repositorio del autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: solo inglés.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Simplificación de resúmenes Cochrane: el adaptador toma un abstract biomédico y genera una versión en lenguaje llano de hasta 256 tokens, adecuada para divulgación a pacientes.
- Investigación en simplificación de texto: sirve como línea base reproducible para la tarea SimpleText de CLEF 2026, con métricas SARI, BLEU y BERTScore ya reportadas.
- Generación de material educativo sanitario: a partir de textos técnicos se obtienen explicaciones accesibles para folletos o guías para pacientes, siempre con revisión humana.
- Preprocesado en pipelines de divulgación científica: integrado en un flujo que detecte pasajes complejos y los reescriba antes de publicación.
- Evaluación comparativa de adaptadores LoRA: al ser un adaptador pequeño (0,1 GB) sobre un base de 3B, permite experimentar con bajo coste de almacenamiento y despliegue.
- Docencia en PLN biomédico: ejemplo práctico de ajuste LoRA con dataset documentado y configuración de entrenamiento completa para cursos universitarios.

## Benchmarks y rendimiento

Evaluación sobre el split de test del proyecto (502 muestras), escala 0-100 según la implementación del proyecto:

| Metrica | Puntuacion |
|---|---:|
| SARI | 35,69 |
| BLEU | 12,77 |
| BERTScore F1 | 85,74 |

No se han publicado resultados comparativos frente a otros modelos o adaptadores en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA en sí ocupa 0,1 GB; el modelo base de 3B requiere aproximadamente 6-7 GB en FP16 y 2-3 GB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16; el script interactivo del proyecto exige una GPU CUDA.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y superiores; en 8 GB con cuantización.
- Opciones de despliegue: el proyecto proporciona scripts propios (`interactive.py`) sobre PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-SimpleText-Document | 3B + LoRA | 1024 entrada / 256 salida (entrenamiento) | Simplificación biomédica documental | llama3.2 | Hugging Face (0 descargas) |
| Modelo base Llama-3.2-3B-Instruct | 3B | 128K (nativo del base) | Instrucciones generales | llama3.2 | Hugging Face (gated) |
| Adaptadores SimpleText de la literatura | No disponible | No disponible | Simplificación de frases | Variable | No disponible en esta búsqueda |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Puede omitir resultados numéricos importantes o alterar el significado de las conclusiones científicas.
- El texto generado puede conservar terminología compleja o contener inexactitudes factuales.
- Uso previsto para investigación y educación; las salidas requieren verificación humana y no constituyen consejo médico.
- Solo inglés; no cubre otros idiomas.
- El contexto de entrenamiento es corto (1024 tokens de entrada, 256 de salida), lo que limita documentos largos.
- Licencia llama3.2: el uso y la redistribución están sujetos a los términos del modelo base, incluida la política de uso aceptable de Meta.
- No es un modelo autónomo: requiere acceso al modelo base gated de Meta.
- Sin descargas ni validación externa; el rendimiento reportado procede de un único split interno del proyecto.
- Riesgo de sesgo heredado del corpus Cochrane-auto y del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/fylypredkin/Llama-3.2-3B-SimpleText-Document
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/ubejtemena/SPJ-SimpleText
- CLEF SimpleText 2026: no disponible en la información proporcionada.
- Paper asociado: no disponible.
