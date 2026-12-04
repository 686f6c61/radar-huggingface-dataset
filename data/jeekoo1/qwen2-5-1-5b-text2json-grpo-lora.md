# jeekoo1/qwen2.5-1.5b-text2json-grpo-lora

## Resumen

Qwen2.5-1.5B Text-to-JSON (QLoRA + GRPO) es un adaptador LoRA desarrollado por el usuario jeekoo1 sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su proposito es convertir frases en objetos JSON con entidades nombradas extraidas, siempre con las mismas ocho claves fijas: art, building, event, location, organization, other, person y product. El adaptador ensena al modelo a devolver una estructura JSON valida y consistente en lugar de texto libre, lo que lo hace directamente consumible por pipelines de extraccion de informacion.

El modelo resuelve el problema clasico de la extraccion de entidades nombradas (NER) con salida estructurada. El modelo base, sin ajuste, solo genera JSON valido en el 49,5% de los casos y acierta la estructura del esquema en el 47,3%. Tras el ajuste supervisado con QLoRA y una fase posterior de aprendizaje por refuerzo con GRPO, el adaptador alcanza un 99,9% de JSON valido y de esquema correcto, con un F1 de entidades de 0,668 y un 40,4% de coincidencia exacta sobre 1.000 frases del conjunto de test de Few-NERD.

Es relevante para desarrolladores que necesitan convertir texto no estructurado en JSON fiable con un modelo pequeno (1.500 millones de parametros) que cabe en GPUs de consumo. El adaptador ocupa unos 0,1 GB y se entrena en aproximadamente 1,5 horas por fase en una unica GPU T4 de Kaggle, lo que lo hace reproducible y economico. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre el modelo base |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | Entrenado con QLoRA en 4-bit NF4; el adaptador se puede cargar sobre el base en precision completa o cuantizado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros. El ajuste se realiza en dos fases. La primera es un ajuste supervisado (SFT) con QLoRA: el modelo base se carga en 4-bit NF4 y se anaden adaptadores LoRA con rango 16, alpha 32 y dropout 0,05 en todas las proyecciones de atencion y MLP. Se usan 3.000 frases del split de entrenamiento supervisado de Few-NERD (ocho tipos gruesos de entidad) convertidas a objetivos JSON. La perdida se calcula solo sobre la respuesta JSON, no sobre el prompt. El entrenamiento dura 2 epocas con tasa de aprendizaje 2e-4 y tamano de lote efectivo 16, en aproximadamente 1,5 horas en una T4.

La segunda fase aplica GRPO (Group Relative Policy Optimization) sobre el adaptador SFT, continuando en 4-bit. Se usan frases de un pool de 2.000 oraciones de entrenamiento que el SFT no vio. Las recompensas son dos: formato (JSON valido con exactamente las ocho claves, peso 0,3) y F1 de entidades por frase (peso 1,0), calculadas con el mismo codigo que la evaluacion. Se muestrean 8 respuestas por frase con temperatura 0,9, tasa de aprendizaje 2e-6, sin penalizacion KL y 300 pasos, en otras 1,5 horas en una T4. La innovacion principal es el uso de GRPO para reforzar el cumplimiento estricto del esquema JSON y mejorar los tipos de entidad mas dificiles.

## Capacidades

- Extraccion de entidades nombradas con salida JSON estructurada y esquema fijo de ocho claves.
- Generacion de JSON valido de forma consistente (99,9% en la evaluacion del autor).
- Cumplimiento estricto del esquema: siempre devuelve las ocho claves, con listas vacias cuando no hay entidades.
- Manejo de ocho tipos de entidad: art, building, event, location, organization, other, person y product.
- Extraccion de entidades tal como aparecen literalmente en el texto de entrada.
- Capacidad multilingue limitada: solo entrenado y evaluado en ingles.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento explicito.
- No se documenta soporte de vision ni audio.

## Casos de uso

- Extraccion de entidades en pipelines de datos: el modelo convierte frases de texto libre en JSON con claves fijas, lo que permite insertar directamente el resultado en bases de datos o indices de busqueda sin postprocesado.
- Enriquecimiento de articulos y documentos: dado un corpus de frases en ingles, se pueden extraer personas, organizaciones y localizaciones para construir grafos de conocimiento o metadatos de busqueda.
- Preprocesado para sistemas de recomendacion o analitica: la salida JSON uniforme facilita el consumo por parte de sistemas downstream que esperan un esquema estable.
- Prototipado rapido de NER: al ser un adaptador pequeno (0,1 GB) sobre un modelo de 1,5B, se puede desplegar en una GPU de consumo para validar un caso de uso de extraccion antes de invertir en modelos mayores.
- Anotacion asistida de datos: el modelo puede generar borradores de anotaciones JSON que un humano revisa, acelerando la creacion de datasets etiquetados.
- Integracion en entornos con recursos limitados: al caber en GPUs de consumo y entrenarse en una T4, es adecuado para despliegues en edge o en estaciones de trabajo sin infraestructura de datacenter.
- Extraccion de entidades sobre textos de Wikipedia y dominios similares: es el dominio de entrenamiento, por lo que ofrece la mayor calidad alli.

## Benchmarks y rendimiento

Resultados sobre 1.000 frases reservadas del split de test de Few-NERD, segun el autor:

| Modelo | JSON valido | Esquema correcto | F1 de entidades | Coincidencia exacta |
|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct, solo prompt | 49,5% | 47,3% | 0,19 | 5,9% |
| SFT con QLoRA | 99,9% | 99,9% | 0,662 | 39,2% |
| Este adaptador (SFT + GRPO) | 99,9% | 99,9% | 0,668 | 40,4% |

F1 por tipo de entidad con el adaptador GRPO: person 0,86; location 0,73; art 0,62; organization 0,60; building 0,58; other 0,53; event 0,50; product 0,35.

El autor indica que la mejora sobre SFT es pequena (12 frases mas exactas de 1.000) y que solo se guardaron 50 salidas por modelo, por lo que no hay test de significacion estadistica.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1,5B en 4-bit NF4 ocupa aproximadamente 1-1,5 GB; en FP16 unos 3 GB. El adaptador LoRA anade una cantidad minima (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en 4-bit; una T4, RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes.
- Opciones de despliegue: transformers con PEFT (metodo documentado por el autor); tambien es posible fusionar el adaptador y exportar a otros formatos, aunque no se documenta explicitamente en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Entrenamiento: aproximadamente 1,5 horas por fase (SFT y GRPO) en una unica T4 de Kaggle.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 de entidades (Few-NERD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-1.5B + QLoRA + GRPO) | 1,5B | no disponible | 0,668 | Apache 2.0 | Hugging Face (16 descargas) |
| Qwen2.5-1.5B-Instruct sin ajuste | 1,5B | no disponible | 0,19 | Apache 2.0 | Hugging Face |
| Adaptador SFT previo del mismo autor | 1,5B | no disponible | 0,662 | Apache 2.0 | Hugging Face (jeekoo1/qwen2.5-1.5b-text2json-lora) |

No se dispone de datos de benchmarks de otros modelos comparables de NER con salida JSON en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con frases de Wikipedia en ingles; se espera menor calidad en textos muy distintos como tuits o notas medicas.
- Sigue las convenciones de etiquetado de Few-NERD, por ejemplo las nacionalidades como "American" se etiquetan como location, lo que puede no coincidir con otros esquemas.
- Los tipos product y event son los mas debiles (F1 0,35 y 0,50), con riesgo elevado de omisiones o falsos positivos en esas categorias.
- El prompt de instruccion debe coincidir exactamente con el usado en entrenamiento; variaciones pueden degradar el cumplimiento del esquema.
- La mejora sobre el adaptador SFT es marginal y sin test de significacion estadistica (solo 50 salidas guardadas por modelo).
- Riesgo de alucinacion en entidades: el modelo puede devolver entidades que no aparecen literalmente en el texto o fallar en entidades poco frecuentes.
- Solo soporta ingles; no hay evaluacion en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las limitaciones del modelo base Qwen2.5-1.5B-Instruct.
- Modelo con pocas descargas (16) y sin likes, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jeekoo1/qwen2.5-1.5b-text2json-grpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Adaptador SFT previo: https://huggingface.co/jeekoo1/qwen2.5-1.5b-text2json-lora
- Repositorio con codigo y detalles de entrenamiento: https://github.com/abdelatifel/llm-text-to-json
- Dataset Few-NERD: https://huggingface.co/datasets/DFKI-SLT/few-nerd
