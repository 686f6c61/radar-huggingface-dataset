# bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_167b0df0

## Resumen

NovoMolGen_qwen3_0_5m_smiles_gpe_167b0df0 es un punto de control de un modelo de lenguaje químico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generación de texto basado en la arquitectura Qwen3, especializado en la generación de moléculas representadas en formato SMILES y entrenado bajo parametrización de actualización máxima (muP). Con 528.512 parámetros totales y una anchura de modelo (`d_model`) de 64, es un modelo extremadamente pequeño orientado a tareas de química computacional más que a propósito general.

El modelo se distribuye en formato safetensors y es compatible con la librería transformers, además de contar con soporte para text-generation-inference y endpoints compatibles. Su relevancia radica en que aplica muP con anchura base 384, lo que permite escalar el comportamiento del modelo entre distintos tamaños sin reajustar hiperparámetros, y en que está especializado en un dominio concreto (generación molecular) donde los modelos generalistas no rinden de forma fiable.

La licencia es Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de descubrimiento de fármacos o materiales, siempre que se respete la corrección de escala de logits impuesta por muP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 528.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio químico, no multilingüe general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal estándar para generación de texto, pero con una anchura de modelo (`d_model`) de 64 y un total de 528.512 parámetros. Está entrenado bajo parametrización de actualización máxima (muP) con anchura base `d_base = 384`, lo que implica que los logits en la salida deben escalarse mediante el factor `logit_mult = 384 / d_model`. Para este checkpoint, `d_model = 64`, por lo que `logit_mult = 6`.

El entrenamiento se ha realizado sobre datos de química y generación molecular en formato SMILES, según indican las etiquetas del repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La innovación técnica destacable es el uso de muP, que permite transferir hiperparámetros óptimos entre anchuras de modelo y facilita el escalado de la familia NovoMolGen.

## Capacidades

- Generación de texto en el dominio de la química, en particular cadenas SMILES que representan moléculas.
- Generación de moléculas válidas y diversas, orientada a tareas de diseño molecular.
- Compatibilidad con la librería transformers y con text-generation-inference.
- Soporte para endpoints compatibles con la API de generación de texto.
- No se ha documentado soporte de tool calling, function calling ni razonamiento multi-paso.
- No se ha documentado capacidad multilingüe ni de visión, audio o modo de razonamiento extendido.

## Casos de uso

- Generación de bibliotecas de moléculas candidatas: el modelo puede muestrear cadenas SMILES para construir conjuntos de moléculas que se filtran posteriormente con criterios de drug-likeness (Lipinski, QED) en pipelines de cribado virtual.
- Aumento de datos para modelos predictivos de propiedades: se pueden generar moléculas sintéticas para ampliar datasets de entrenamiento de modelos de predicción de actividad, solubilidad o toxicidad.
- Exploración de espacio químico en descubrimiento temprano de fármacos: el modelo sirve como generador previo a modelos de docking o de dinámica molecular, reduciendo el coste de enumerar combinaciones manualmente.
- Integración en pipelines de CI/CD de química computacional: al ser compatible con transformers y text-generation-inference, puede desplegarse como servicio de generación molecular dentro de flujos automatizados de validación de candidatos.
- Prototipado de modelos muP a pequeña escala: por su tamaño reducido (528.512 parámetros), es útil para validar configuraciones de muP y flujos de carga con `load_novomolgen` antes de escalar a checkpoints mayores de la familia.
- Docencia e investigación en modelos de lenguaje para química: su pequeño tamaño permite ejecutarlo en CPU o en GPU de gama baja para experimentos de generación condicionada y análisis de la escala de logits bajo muP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado que el modelo tiene 528.512 parámetros (aproximadamente 2 MB en fp32 y 1 MB en fp16).
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo cabe holgadamente en tarjetas como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en equipos sin GPU.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen`), text-generation-inference y endpoints compatibles; no se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera una latencia muy baja, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_0_5m_smiles_gpe_167b0df0 | 528.512 | no disponible | Química (SMILES) | Apache 2.0 | Hugging Face |
| Modelos Qwen3 de propósito general | desde cientos de millones | no disponible | Texto general | Apache 2.0 (según variante) | Hugging Face |
| Modelos de generación molecular basados en transformers (p. ej. ChemGPT, MolGPT) | no disponible | no disponible | Química (SMILES) | variable | Hugging Face / GitHub |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la comparación se limita a categoría, dominio y licencia.

## Limitaciones y advertencias

- El modelo requiere aplicar el multiplicador de lectura muP (`logit_mult = 384 / d_model = 6`) para obtener logits con temperatura efectiva correcta; usarlo directamente con `AutoModelForCausalLM` produce resultados incorrectos.
- Sesgos conocidos: no documentados, pero al entrenarse sobre datos químicos puede reflejar sesgos de las bases de datos de moléculas utilizadas.
- Riesgo de alucinación: puede generar cadenas SMILES sintácticamente inválidas o químicamente inverosímiles; se recomienda validación con herramientas como RDKit antes de su uso.
- Limitaciones de contexto e idioma: no se ha documentado la longitud de contexto ni capacidades multilingües; el modelo está orientado exclusivamente al dominio químico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribución.
- Caveats para producción: el tamaño reducido limita la calidad de generación frente a modelos mayores; conviene combinarlo con filtros químicos y validación automática. El repositorio no incluye documentación sobre el tokenizador ni sobre el formato exacto de las cadenas SMILES esperadas.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_0_5m_smiles_gpe_167b0df0
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
