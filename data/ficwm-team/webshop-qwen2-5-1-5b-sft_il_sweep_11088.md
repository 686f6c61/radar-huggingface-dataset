# ficwm-team/webshop-qwen2.5-1.5b-sft_il_sweep_11088

## Resumen

El modelo `ficwm-team/webshop-qwen2.5-1.5b-sft_il_sweep_11088` es un conjunto de adaptadores LoRA (PEFT) entrenados sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct` para tareas del entorno WebShop, un benchmark de compras web simuladas orientado a agentes. Lo desarrolla el equipo `ficwm-team` y se publica bajo licencia Apache 2.0. No se trata de un modelo de pesos completos, sino de adaptadores que deben combinarse con el modelo base para su uso.

La model card es extremadamente escueta: indica que corresponde a la Tabla 15 de un trabajo no referenciado, que la cohorte de world-model alineado contiene 11.088 unidades fuente y que la cohorte común de IL contiene 11.088 registros por época. Los directorios se organizan como `table15/<method>/seed<seed>/il<epoch>p0`. No se aportan datos sobre hiperparámetros, dataset, métricas ni metodología más allá de esa estructura.

Por el tamaño del repositorio (36,7 GB) y la naturaleza PEFT del artefacto, se infiere que contiene múltiples adaptadores LoRA correspondientes a barridos de entrenamiento por método, semilla y época. Es relevante para investigadores que reproduzcan experimentos de aprendizaje por imitación (IL) sobre agentes en WebShop con Qwen2.5-1.5B como política base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones (modelo base); adaptadores LoRA de rango no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el base Qwen2.5 soporta hasta 32.768 tokens, dato no confirmado para este artefacto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un conjunto de adaptadores LoRA de bajo rango aplicados sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.500 millones de parámetros. El entrenamiento corresponde a un barrido de aprendizaje por imitación (IL) sobre el entorno WebShop, con cohortes de 11.088 unidades fuente (world-model alineado) y 11.088 registros por época (cohorte común de IL). Los directorios se estructuran por método, semilla e iteración de IL (`il<epoch>p0`), lo que sugiere múltiples configuraciones entrenadas en paralelo para un estudio comparativo.

No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del uso de LoRA para eficiencia en el ajuste.

## Capacidades

- Ajuste específico para el entorno WebShop: selección de productos, navegación de catálogo y compra simulada mediante acciones de agente.
- Aprendizaje por imitación de trayectorias expertas en WebShop (según la estructura `il<epoch>p0`).
- Hereda las capacidades del modelo base Qwen2.5-1.5B-Instruct: generación de texto, razonamiento básico y comprensión multilingüe (hasta 29 idiomas según el modelo base, aunque no confirmado para este adaptador).
- Soporte potencial de tool calling y formato de conversación del modelo base (no verificado en la model card).
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso

- Investigación en agentes de compra web: reproducir los experimentos de la Tabla 15 del trabajo asociado, cargando el adaptador correspondiente a cada método, semilla y época para comparar curvas de aprendizaje por imitación.
- Evaluación de políticas de IL en WebShop: usar los múltiples adaptadores del barrido para medir la varianza entre semillas y la evolución por época en tareas de selección de producto.
- Baseline para comparación de métodos de alineación: servir como referencia SFT/IL frente a variantes con world-model alineado en el mismo entorno.
- Estudio de eficiencia de LoRA en modelos pequeños: analizar cómo adaptadores de bajo rango sobre 1.5B capturan habilidades de agente sin reentrenar el modelo completo.
- Reproducibilidad de resultados: el repositorio de 36,7 GB conserva todos los checkpoints del barrido, útil para replicar métricas publicadas en el paper de referencia.
- Prototipado de agentes conversacionales de dominio restringido: combinar el adaptador con el base para experimentar con diálogos de compra controlados en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en FP16 requiere aproximadamente 3 GB; en cuantización de 8 bits, unos 1,6 GB; en 4 bits, alrededor de 1 GB. Los adaptadores LoRA añaden una sobrecarga mínima (decenas de MB).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente para el modelo base en FP16. Para servir múltiples adaptadores en paralelo se recomienda A100 o H100.
- Cabe en GPU consumer: sí, en todas las GPU modernas con 4 GB o más.
- Opciones de despliegue: vLLM (con soporte de adaptadores LoRA), Hugging Face PEFT + Transformers, llama.cpp (requiere conversión a GGUF del modelo base y fusión del adaptador), Ollama (previa fusión), TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop-qwen2.5-1.5b-sft_il_sweep_11088 | 1.5B (base) + LoRA | no disponible | Apache 2.0 | Hugging Face (PEFT) | Adaptadores para WebShop IL |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | Apache 2.0 | Hugging Face | Modelo base generalista |
| Otros adaptadores WebShop sobre Qwen2.5-1.5B | 1.5B (base) + LoRA | no disponible | Apache 2.0 | Hugging Face | No se dispone de comparativa numérica |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas específicas.
- El adaptador está entrenado exclusivamente para el entorno WebShop; su uso fuera de ese dominio puede degradar el rendimiento respecto al modelo base.
- Al ser un artefacto de investigación (barrido de experimentos), no se garantiza su robustez en producción ni se aportan métricas de calidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también debe cumplir su propia licencia Apache 2.0.
- El repositorio de 36,7 GB contiene múltiples adaptadores; es necesario seleccionar el subdirectorio correcto (`table15/<method>/seed<seed>/il<epoch>p0`) para el experimento deseado.
- No se especifica el rango LoRA ni los hiperparámetros, lo que dificulta la reproducibilidad exacta sin el paper de referencia.
- No hay información sobre el proceso de entrenamiento (datos, épocas, optimizador), lo que limita la evaluación de posibles sesgos introducidos.

## Enlaces

- Hugging Face: https://huggingface.co/ficwm-team/webshop-qwen2.5-1.5b-sft_il_sweep_11088
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado enlaces adicionales (paper, blog, repositorio o demo) en la información disponible.
