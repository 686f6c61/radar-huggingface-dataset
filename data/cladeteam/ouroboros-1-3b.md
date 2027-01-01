# CladeTeam/Ouroboros-1.3B

## Resumen

Ouroboros-1.3B (publicado internamente como Ouroboros-1.2B según la convención de nombres del paper) es un modelo bidireccional de tipo T5 desarrollado por CladeTeam para tareas de biología computacional que unen el diseño de proteínas de novo con la comprensión funcional de las mismas. El modelo traduce en ambas direcciones entre lenguaje natural (inglés) y secuencias de proteínas: anotación funcional proteína-a-texto y diseño condicionado por texto de secuencias proteicas.

La arquitectura emplea dos pilas T5 ("dual T5") con anchura 1024, FFN de 4096, 24 capas de encoder y decoder y 16 cabezas de atención. Dentro de cada modalidad, los pesos Q/K/V/O de la self-attention y los LayerNorm se comparten entre encoder y decoder, mientras que los FFN son independientes; la proyección cross-modal inversa es la transpuesta de la directa. El modelo cuenta con 1.242.241.024 parámetros entrenables independientes (1.543.755.776 parámetros totales en los metadatos del Hub) y un contexto de 512 tokens.

Es relevante porque propone un único checkpoint bidireccional para dos tareas habitualmente separadas (comprensión y diseño), con soporte de adaptación LoRA y artefactos específicos publicados para aplicaciones concretas como PETase (enzima degradadora de plásticos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual T5 (dos pilas encoder-decoder T5 con pesos compartidos intra-modalidad y proyección cross-modal transpuesta) |
| Parametros totales | 1.543.755.776 (metadatos del Hub); 1.242.241.024 parámetros entrenables independientes según la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (inferencia por defecto en FP32; soporte de bfloat16 en GPU) |
| Idiomas soportados | Inglés (texto) y secuencias de proteínas |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato propietario `ouroboros-dual-v1`) |

## Arquitectura y entrenamiento

Ouroboros-1.3B es un transformer encoder-decoder de tipo T5 duplicado en dos modalidades (texto y proteína). Cada pila tiene anchura 1024, FFN de 4096, 24 capas en encoder y 24 en decoder, y 16 cabezas de atención. La innovación estructural principal es el ahorro de parámetros mediante el intercambio de pesos: dentro de cada modalidad, las proyecciones Q/K/V/O de la self-attention y los LayerNorm se comparten entre encoder y decoder, mientras que los FFN permanecen independientes. La proyección cross-modal de vuelta (proteína a texto) se implementa como la transpuesta de la proyección directa (texto a proteína), lo que reduce el número de parámetros entrenables independientes a 1.242.241.024.

El modelo se presenta como el checkpoint completo asociado al trabajo "Unifying protein de novo design and comprehension by bridging natural and molecular languages". No se han proporcionado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Los tokenizadores se distribuyen por separado: `Rostlab/prot_t5_xl_uniref50` para proteínas y `google-t5/t5-base` para texto. El modelo no se carga con `AutoModel.from_pretrained`, sino mediante el runtime propio de Ouroboros.

## Capacidades

- Anotación funcional de proteínas (protein-to-text): genera descripciones en inglés a partir de secuencias proteicas.
- Diseño de proteínas condicionado por texto (text-to-protein): genera secuencias proteicas a partir de una descripción funcional en lenguaje natural.
- Bidireccionalidad en un único checkpoint: ambas direcciones comparten pesos y se sirven desde el mismo artefacto.
- Adaptación LoRA: soporte para fine-tuning eficiente en parámetros, con adaptadores publicados (por ejemplo, PETase).
- Procesamiento de entradas en formato JSON estructurado (`id` + `seq` o `id` + `text`).
- Soporte de inferencia en bfloat16 en GPU para reducir el almacenamiento de parámetros.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Anotación funcional automatizada de proteínas: el modelo recibe secuencias en JSON y devuelve descripciones funcionales en inglés, útil para priorizar candidatos en cribados masivos donde la anotación manual no escala.
- Diseño de enzimas industriales: dada una descripción textual de la actividad deseada, el modelo propone secuencias candidatas que después se validan experimentalmente; el adaptador PETase publicado ilustra este flujo para enzimas degradadoras de plásticos.
- Enriquecimiento de bases de datos proteómicas: generación de anotaciones preliminares para secuencias sin caracterizar, como paso previo a la revisión por expertos.
- Filtrado en pipelines de descubrimiento de fármacos: anotación rápida de bibliotecas de péptidos y proteínas para descartar candidatos sin función plausible antes de ensayos costosos.
- Generación de datos sintéticos para entrenamiento: producción de pares texto-secuencia para aumentar datasets de modelos auxiliares de biología computacional.
- Fine-tuning con LoRA para dominios específicos: adaptación del backbone a familias proteicas concretas (como el caso PETase) con coste de entrenamiento reducido gracias al intercambio de pesos.
- Herramienta de apoyo en laboratorio: consulta interactiva donde el investigador describe una función y obtiene secuencias de partida para experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 6,2 GB solo para pesos (1.543.755.776 parámetros × 4 bytes), más overhead de activaciones y KV cache; se recomienda reservar al menos 8 GB.
- VRAM estimada en bfloat16: aproximadamente 3,1 GB para pesos, más activaciones; cabe en GPUs consumer de 8 GB o superiores.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 (RTX 3060 Ti, RTX 4070, RTX 4090); A100 o H100 para FP32 o procesamiento por lotes.
- Cabe en GPU consumer: sí, en bfloat16 en tarjetas de 8 GB o más.
- Opciones de despliegue: runtime propio de Ouroboros (`scripts/download_weights.py`, `quickstart.sh`); no es compatible con `AutoModel.from_pretrained`, por lo que vLLM, TGI, llama.cpp y Ollama no están soportados de forma nativa según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouroboros-1.3B | 1.543.755.776 totales (1.242.241.024 entrenables) | 512 tokens | Proteína-a-texto y texto-a-proteína bidireccional | No disponible | Hugging Face (CladeTeam) |
| ProtT5-XL-UniRef50 | No disponible en la información | No disponible | Representaciones y anotación de proteínas | No disponible | Hugging Face (Rostlab); usado como tokenizador de proteínas por Ouroboros |
| T5-base | No disponible en la información | No disponible | Texto general | No disponible | Hugging Face (google-t5); usado como tokenizador de texto por Ouroboros |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Las secuencias y anotaciones generadas requieren evaluación específica de la tarea; el modelo no garantiza validez biológica de las proteínas diseñadas.
- Contexto limitado a 512 tokens, lo que restringe secuencias proteicas largas y descripciones textuales extensas.
- Solo soporta inglés como idioma de texto.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- El formato de pesos es propietario (`ouroboros-dual-v1`) y requiere el runtime de Ouroboros; no es directamente interoperable con ecosistemas estándar como transformers, vLLM o llama.cpp.
- Los tokenizadores deben descargarse por separado, lo que añade pasos de configuración y riesgo de desalineación de versiones.
- Riesgo de alucinación en anotaciones funcionales: el modelo puede generar descripciones plausibles pero incorrectas para secuencias poco representadas en el entrenamiento.
- Sesgos desconocidos: no se ha publicado información sobre la composición del dataset de entrenamiento ni sobre sesgos hacia familias proteicas concretas.
- Los adaptadores LoRA (como PETase) deben usarse con la revisión y checksum del backbone especificados en su manifiesto; mezclar revisiones puede invalidar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CladeTeam/Ouroboros-1.3B
- Adaptador PETase: https://huggingface.co/CladeTeam/Ouroboros-1.2B-PETase
- Repositorio de código: https://github.com/CladeTeam/ouroboros
- Tokenizador de proteínas: https://huggingface.co/Rostlab/prot_t5_xl_uniref50
- Tokenizador de texto: https://huggingface.co/google-t5/t5-base
