# kjarni-ai/Llama-3.2-1B-Instruct

## Resumen

Llama-3.2-1B-Instruct es un modelo de lenguaje de 1.235.814.400 parámetros (aproximadamente 1,24 mil millones) desarrollado originalmente por Meta y publicado en septiembre de 2024. Esta ficha concreta, alojada por kjarni-ai, es una réplica byte a byte del checkpoint oficial de Meta, redistribuida para que pueda ejecutarse localmente a través de la librería Kjarni sin necesidad de cuenta ni token de Hugging Face. No incorpora ningún ajuste fino, fusión ni modificación de pesos: el único cambio respecto al original es el README, un fichero NOTICE y la inclusión de una cuantización GGUF Q4_K_M de bartowski.

El modelo está pensado para conversación, respuestas cortas y reescritura de texto, con un enfoque de despliegue ligero: funciona en CPU de portátil y ocupa alrededor de 2,5 GB en su variante cuantizada. Su relevancia actual reside en la facilidad de integración mediante una única librería nativa (sin runtime de Python ni servicio en la nube) con enlaces para Python, Rust, C#, C++, Go y línea de comandos.

Arquitectura transformer decoder-only de Meta, contexto declarado de hasta 128.000 tokens y soporte oficial para ocho idiomas (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés). La licencia es la Llama 3.2 Community License, con las restricciones habituales de la Acceptable Use Policy de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, según model card de Meta) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (según model card de Meta) |
| Tipos de cuantizacion | 4-bit GGUF Q4_K_M (bartowski); pesos safetensors en precisión original |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors y GGUF |
| Modelo base | meta-llama/Llama-3.2-1B-Instruct (revision 9213176726f574b556790deb65791e0c5aa438b6) |
| Libreria de despliegue | kjarni (0.8.3 o superior) |
| Tamano del repositorio | 3,3 GB |
| Fecha de creacion del repo | 2026-11-28 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.2, con 1,24 mil millones de parámetros y sin mezcla de expertos. Esta ficha no aporta detalles propios sobre la composición del dataset de entrenamiento, el número de tokens vistos ni las etapas de alineación (RLHF/DPO); la model card remite explícitamente a la documentación de Meta para esos datos. Tampoco se describen innovaciones técnicas específicas más allá de las propias de la familia Llama 3.2.

La aportación de kjarni-ai no es de entrenamiento sino de empaquetado y distribución: los pesos son idénticos al checkpoint oficial, se omite la carpeta `original/` con el checkpoint PyTorch de Meta (los safetensors contienen el mismo modelo) y se añade una copia sin modificar de la cuantización Q4_K_M de bartowski en la revisión `067b946cf014b7c697f3654f621d577a3e3afd1c`. El objetivo es que el modelo se descargue y ejecute desde la propia librería Kjarni, con soporte opcional de GPU (`--gpu` o `device="gpu"`) y de pesos de 4 bits (`--gguf` o `quantized=True`).

## Capacidades

- Generación de texto conversacional y respuestas cortas en ocho idiomas.
- Reescritura y reformulación de texto.
- Respuestas a preguntas factuales y explicaciones breves (el ejemplo de la model card responde qué es una tabla hash).
- Ejecución local en CPU sin Python, servidor ni servicio en la nube, mediante la librería Kjarni.
- Integración multi-lenguaje: CLI, Python, Rust, C#, C++23 y Go.
- Aceleración opcional por GPU y cuantización de 4 bits para reducir memoria y aumentar velocidad en CPU.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el repositorio).
- No se documentan en esta ficha capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido; deben consultarse en la model card de Meta.

## Casos de uso

- Asistente de chat local en escritorio: la librería Kjarni permite lanzar un chat sin cuenta ni token, con descarga automática del modelo en el primer uso, adecuado para entornos con requisitos de privacidad o sin conectividad.
- Respuestas cortas y FAQ en aplicaciones embebidas: con 1,24 mil millones de parámetros y cuantización Q4_K_M, el modelo cabe en portátiles modestos y responde con latencia baja en CPU.
- Reescritura y corrección de texto: útil para normalizar notas, resúmenes breves o reformulación de párrafos en herramientas de productividad.
- Prototipado rápido de pipelines de generación de texto: la API en Python, Rust, C#, C++, Go y CLI reduce el coste de integración en pruebas de concepto.
- Aplicaciones de escritorio nativas: el ejemplo `qt-local-llm-chat` en C++ con Qt Quick demuestra la integración en una app de escritorio sin dependencias de Python.
- Despliegue en dispositivos con GPU modesta: la opción `--gpu` permite acelerar la inferencia cuando hay una GPU disponible, manteniendo la ruta CPU como fallback.
- Filtrado y clasificación ligera de texto en local: el modelo puede emplearse para tareas de etiquetado o reformulación de baja complejidad donde no se requiere un modelo de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta ficha remite a la model card de Meta para las evaluaciones de rendimiento y seguridad, pero no incluye cifras propias.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo completo ocupa aproximadamente 2,5 GB en la variante cuantizada de 4 bits y el repositorio completo pesa 3,3 GB.
- GPU recomendadas: no se especifican modelos concretos; la librería admite ejecución en GPU mediante `--gpu` o `device="gpu"`.
- Cabe en GPU de consumo: sí, según la model card, que describe el modelo como "rápido incluso en la CPU de un portátil"; no se detallan modelos concretos de GPU.
- Opciones de despliegue: librería Kjarni 0.8.3 o superior (CLI, Python, Rust, C#, C++23, Go); pesos safetensors y GGUF Q4_K_M.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-1B-Instruct (kjarni-ai) | 1.235.814.400 | 128.000 tokens | Llama 3.2 Community License | Hugging Face, via Kjarni |
| meta-llama/Llama-3.2-1B-Instruct (original) | 1.235.814.400 | 128.000 tokens | Llama 3.2 Community License | Hugging Face (requiere cuenta/token) |
| Llama-3.2-3B-Instruct | no disponible en la informacion proporcionada | no disponible | Llama 3.2 Community License | Hugging Face |

No se dispone en la información proporcionada de datos de rendimiento comparado con alternativas de la misma categoría; la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Es una réplica sin modificaciones del modelo de Meta: hereda todos sus sesgos, riesgos de alucinación y limitaciones de idioma.
- Con 1,24 mil millones de parámetros, la capacidad de razonamiento complejo, matemáticas avanzadas y código es limitada en comparación con modelos de mayor tamaño.
- El soporte multilingüe está oficialmente declarado para ocho idiomas; el rendimiento fuera de ellos no está garantizado.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial y obliga a cumplir la Acceptable Use Policy de Meta; debe revisarse antes de un despliegue en producción.
- Kjarni y este alojamiento no están afiliados ni respaldados por Meta.
- No se documentan en esta ficha capacidades de tool calling, agentes o visión; conviene verificar la model card de Meta si se necesitan.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a los pesos originales; para tareas sensibles a la calidad conviene usar los safetensors.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/Llama-3.2-1B-Instruct
- Modelo base en Hugging Face: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Cuantización GGUF de bartowski: https://huggingface.co/bartowski/Llama-3.2-1B-Instruct-GGUF
- Documentación de Kjarni: https://kjarni.ai
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo Qt Quick en C++: https://github.com/kjarni-ai/kjarni-examples/tree/main/qt-local-llm-chat
