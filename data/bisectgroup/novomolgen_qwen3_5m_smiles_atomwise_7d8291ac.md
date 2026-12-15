# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_7d8291ac

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado de tipo causal (arquitectura Qwen3) orientado a la generación de moléculas representadas como cadenas SMILES. Lo desarrolla el grupo bisectgroup y se publica como checkpoint de la familia NovoMolGen, con un tamaño de 4.755.840 parámetros (aproximadamente 4,7 millones), lo que lo sitúa en la categoría de modelos muy pequeños, diseñados para entrenamiento e inferencia eficientes en dominios específicos.

El modelo emplea parametrización muP (maximal-update parameterization) con ancho base `d_base = 384`. Para este checkpoint, con `d_model = 192`, el multiplicador de logits es `384 / 192 = 2`. Esto implica que la carga debe hacerse mediante el helper `load_novomolgen`, que instala automáticamente el hook de escalado de la lectura muP; muestrear directamente con `AutoModelForCausalLM` produce temperaturas efectivas incorrectas. El checkpoint está etiquetado con la variante "smiles_atomwise" y un identificador de ejecución (`7d8291ac`).

Su relevancia radica en que ejemplifica el uso de modelos de lenguaje pequeños especializados en química, entrenados con una receta reproducible (muP) y licencia Apache 2.0, lo que facilita su integración en pipelines de generación molecular y experimentación académica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (text-generation) |
| Parámetros totales | 4.755.840 (≈ 4,7 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (dominio químico: cadenas SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer causal estándar para generación de texto, aquí aplicado a un vocabulario de química (SMILES). El checkpoint pertenece a la familia NovoMolGen y se entrenó bajo parametrización muP con ancho base `d_base = 384`; el checkpoint concreto tiene `d_model = 192`, por lo que requiere el multiplicador de lectura `logit_mult = 384 / 192 = 2` para que la temperatura efectiva de muestreo sea correcta. La variante "atomwise" sugiere una tokenización o tratamiento a nivel de átomo de las cadenas SMILES, aunque la model card no detalla el esquema exacto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable documentada es el uso de muP para permitir escalado de ancho y transferencia de hiperparámetros entre tamaños de modelo dentro de la familia NovoMolGen.

## Capacidades

- Generación de texto en el dominio químico: producción de cadenas SMILES que representan moléculas.
- Generación molecular condicionada (variante "smiles_atomwise"), orientada a la exploración de espacio químico.
- Modelado de lenguaje causal autoregresivo estándar (compatible con `text-generation`).
- Compatibilidad con `text-generation-inference` y endpoints según las etiquetas del Hub.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el dominio es SMILES, no lenguaje natural).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Generación de bibliotecas moleculares para cribado virtual: el modelo puede muestrear cadenas SMILES válidas de forma masiva y a bajo coste computacional, dado su tamaño de 4,7 M de parámetros, para alimentar pipelines de docking o filtrado por propiedades.
- Aumento de datos en química computacional: generar moléculas sintéticas que amplíen datasets pequeños de compuestos etiquetados, aprovechando la licencia Apache 2.0 para uso comercial.
- Prototipado de modelos de lenguaje químicos en investigación: servir de línea base reproducible (receta muP) para comparar tokenizaciones atomwise frente a otras alternativas.
- Fine-tuning específico de diana: ajustar el checkpoint con datos de una familia química concreta (por ejemplo, inhibidores de una proteína) y generar análogos, gracias a su reducido tamaño que permite entrenar en una sola GPU consumer.
- Integración en pipelines de descubrimiento de fármacos: usar el modelo como generador previo a módulos de predicción de propiedades (ADMET, solubilidad) dentro de un flujo automatizado.
- Educación y demostraciones de química generativa: desplegar el modelo en entornos ligeros (por ejemplo, con `transformers` o TGI) para ilustrar generación molecular en cursos y talleres.
- Exploración de espacio químico con decodificación controlada: aplicar restricciones o filtros sobre los logits durante el muestreo para sesgar la generación hacia subestructuras deseadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (≈ 19 MB de pesos) y aproximadamente 10 MB en fp16; el checkpoint completo en el repo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM; incluso en CPU con latencia aceptable.
- Opciones de despliegue: `transformers` (mediante `load_novomolgen` para aplicar el escalado muP), `text-generation-inference` (etiqueta `text-generation-inference` presente), endpoints compatibles del Hub. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de una comparativa publicada frente a otros modelos de generación molecular (por ejemplo, ChemGPT, MolGPT o Galactica) en la información proporcionada. A modo orientativo, los modelos de química generativa de tamaño comparable suelen situarse en el rango de millones a cientos de millones de parámetros, pero no se dispone de cifras verificadas para establecer una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 5m (este) | 4,7 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de química generativa | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinación química: como modelo generativo de SMILES, puede producir cadenas sintácticamente inválidas o moléculas inestables; se recomienda validación con RDKit u otras herramientas antes de su uso.
- Requisito crítico de carga: debe cargarse con `load_novomolgen` para aplicar el multiplicador muP (`logit_mult = 2` en este checkpoint). Usar `AutoModelForCausalLM` directamente produce temperaturas efectivas incorrectas.
- Sesgos conocidos: no disponibles; el modelo puede reflejar sesgos del corpus químico de entrenamiento (sobrerrepresentación de ciertas familias moleculares).
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto; el dominio es SMILES, no lenguaje natural multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, con obligación de incluir aviso de licencia y atribución.
- Caveats para producción: el modelo es un checkpoint preentrenado (no ajustado a instrucciones), con 0 descargas y 0 likes en el Hub; se recomienda validar su calidad en la tarea concreta antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_7d8291ac
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
