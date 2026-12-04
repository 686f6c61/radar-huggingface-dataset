# miscalculation/qwen38-27b-astra-sft-g2-s206

## Resumen

Qwen3.8-27B astra-SFT G2 es un ajuste supervisado (SFT) del modelo base Qwen3.8-27B, publicado por el usuario miscalculation en Hugging Face. Se trata de un merge completo de pesos LoRA sobre el modelo base, es decir, un checkpoint consolidado que puede cargarse directamente para servir con vLLM o para continuar el entrenamiento o el ajuste por refuerzo. El modelo conserva la arquitectura Qwen3.5 (etiqueta `qwen3_5` en el repositorio) y cuenta con 27.781.427.952 parámetros totales, lo que lo sitúa en la franja de los 27-28 mil millones de parámetros.

El ajuste se realizó sobre el conjunto de datos astra-sft-v1, compuesto por 832 episodios, con 34 tareas de test reservadas fuera del entrenamiento. La receta G2 presenta una particularidad relevante: el texto de explicación dentro del contenido del asistente se enmascara de la función de pérdida, mientras que las llamadas a herramientas sí se entrenan. Esto apunta a un modelo orientado a agentes y uso de herramientas más que a la generación de explicaciones largas.

El checkpoint corresponde al final de la época 2 de 3, ya que la ejecución se interrumpió antes de completar la tercera época. En el momento de la subida, la evaluación seguía en curso y no había cifras finales publicadas. Es, por tanto, un artefacto de investigación con escasa validación pública, cero descargas y cero likes, sin licencia ni idiomas declarados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, etiqueta `qwen3_5`) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (merge completo de LoRA sobre el base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer de la familia Qwen3.5 con 27.781 millones de parámetros. Sobre ese base se aplicó un ajuste supervisado mediante LoRA con rango r=32 y alpha=64, tasa de aprendizaje 2e-5 y tamaño de lote 8. La torre de visión permaneció congelada durante el entrenamiento, lo que indica que el modelo base incorpora capacidades multimodales y que este ajuste no las modificó. Los pesos LoRA se fusionaron posteriormente en el modelo base, dando lugar a un checkpoint único cargable directamente.

El conjunto de datos astra-sft-v1 contiene 832 episodios, con 34 tareas de test excluidas del entrenamiento. La receta G2 enmascara el texto de explicación del contenido del asistente en la función de pérdida, pero entrena las llamadas a herramientas, lo que orienta el ajuste hacia la emisión correcta de tool calls y no hacia la producción de razonamiento visible. El checkpoint publicado es el final de la época 2 de 3; la ejecución se interrumpió antes de la tercera época. No se especifican el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO posteriores.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.8-27B, si bien el enmascaramiento de las explicaciones en la pérdida sugiere que el modelo puede no estar optimizado para producir cadenas de razonamiento extensas.
- Llamadas a herramientas: es la capacidad central del ajuste; las tool calls se entrenan explícitamente en la receta G2.
- Uso en agentes y razonamiento multi-paso: el formato de episodios del dataset astra-sft-v1 apunta a escenarios de agente con múltiples pasos.
- Capacidades multimodales: el modelo base incluye una torre de visión, aunque esta quedó congelada durante el ajuste y no se ha validado su comportamiento tras el merge.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Modo de razonamiento explícito (etiquetas think): no disponible; no se menciona en la información proporcionada.

## Casos de uso

- Automatización de agentes con herramientas: el ajuste entrena explícitamente las llamadas a herramientas, por lo que es adecuado para orquestar APIs, consultas a bases de datos o acciones sobre sistemas externos en flujos multi-paso.
- Pipelines de agentes de investigación: el formato de episodios del dataset de entrenamiento encaja con tareas donde el modelo debe encadenar acciones y observaciones hasta resolver un objetivo.
- Servicio de inferencia con vLLM: al ser un merge completo en safetensors, puede desplegarse directamente en vLLM sin necesidad de aplicar adaptadores LoRA en tiempo de ejecución.
- Punto de partida para ajuste por refuerzo: la model card lo presenta explícitamente como cargable para entrenamiento posterior o RL, lo que lo hace útil como checkpoint intermedio en un pipeline de alineamiento.
- Experimentación académica con recetas de enmascaramiento de pérdida: la receta G2 (explicaciones fuera de la pérdida, tool calls dentro) es un caso de estudio para investigar cómo afecta el enmascaramiento selectivo al comportamiento del modelo.
- Evaluación comparativa de checkpoints intermedios: al ser el final de la época 2 de 3, sirve para estudiar la evolución del rendimiento entre épocas en un mismo run de SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card indica que la evaluación seguía en curso en el momento de la subida y que no había cifras finales.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27.781 millones de parámetros, en bf16/fp16 se requieren aproximadamente 55,6 GB solo para los pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits bajaría a unos 28 GB y en 4 bits a unos 14-16 GB, aunque no se han publicado versiones cuantizadas.
- GPU recomendadas: para bf16 completo, GPUs de 80 GB como A100 o H100; para servir con tensor parallelism, múltiples A100/H100.
- GPU de consumo: no cabe en bf16 en una RTX 4090 (24 GB); requeriría cuantización agresiva (4 bits) para intentar encajar, sin garantías al no existir GGUF publicado.
- Opciones de despliegue: vLLM es la vía indicada por el autor; también cabría transformers con carga en múltiples GPUs. No hay GGUF ni soporte declarado para llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B astra-SFT G2 | 27,78 B | no disponible | no disponible | Hugging Face, safetensors |
| Qwen3.8-27B (base) | ~27,8 B | no disponible | no disponible | Referenciado como base del ajuste |
| Alternativas de ~27B | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento con modelos de la misma categoría, ya que no hay benchmarks publicados ni datos de contexto o licencia del propio modelo.

## Limitaciones y advertencias

- Sin licencia declarada: no se especifican condiciones de uso comercial, lo que impide asumir permisos de explotación.
- Checkpoint incompleto: corresponde al final de la época 2 de 3 y el run se interrumpió, por lo que no representa el resultado de un entrenamiento completo.
- Evaluación sin finalizar: no hay métricas publicadas, de modo que no puede verificarse la calidad del ajuste.
- Riesgo de alucinación: inherente a los modelos generativos de esta escala; sin evaluación no puede acotarse.
- Sesgos: no documentados; el dataset astra-sft-v1 no se describe en composición ni procedencia.
- Idiomas: no declarados; el comportamiento multilingüe no está garantizado.
- Contexto: longitud no especificada; no debe asumirse la ventana del modelo base sin verificación.
- Capacidades de visión sin validar: la torre visual quedó congelada y no hay pruebas de su comportamiento tras el merge.
- Artefacto de investigación con nula tracción pública (0 descargas, 0 likes) y sin garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/miscalculation/qwen38-27b-astra-sft-g2-s206
