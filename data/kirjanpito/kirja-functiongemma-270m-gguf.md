# kirjanpito/kirja-functiongemma-270m-GGUF

## Resumen

kirja-functiongemma-270m-GGUF es una versión cuantizada en formato GGUF del modelo FunctionGemma 270M de Google, afinado por el usuario kirjanpito para una tarea muy concreta: sugerir la cuenta contable de gasto correspondiente a una compra a partir de un plan contable finlandés. El modelo está pensado para integrarse en kirja, una aplicación de contabilidad de código abierto que se ejecuta localmente en el ordenador del usuario y que funciona sin conexión mediante llama.cpp.

Se trata de un modelo de 268.098.176 parámetros (unos 270 millones), derivado de `google/functiongemma-270m-it` mediante LoRA y posteriormente cuantizado a Q8_0. Su reducido tamaño permite ejecutarlo con alrededor de 0,5 GB de memoria, lo que lo hace apto para equipos modestos. Su relevancia radica en que demuestra un caso de uso muy especializado (contabilidad finlandesa) en un modelo pequeño que cabe en cualquier equipo y funciona de forma local y privada.

El autor advierte de que el modelo realiza una única tarea acotada y de que no fue entrenado para llamar a funciones. Recomienda usar kirja-gemma-4-E2B si el equipo dispone de 8 GB de memoria, y subraya que cada sugerencia debe ser revisada por una persona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/functiongemma-270m-it); detalles completos no disponibles |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (cuantizacion publicada); otras no disponibles |
| Idiomas soportados | Finés (fi) |
| Licencia | Gemma (Gemma Terms of Use y Prohibited Use Policy) |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `google/functiongemma-270m-it` (copia de Unsloth, `unsloth/functiongemma-270m-it`) y fue afinado mediante LoRA con rango 16, tasa de aprendizaje 2e-4 y tamaño de batch 8. Se entrenaron tres épocas y se conservó el adaptador con menor pérdida de validación, que correspondió a la primera época. Posteriormente el adaptador se fusionó con los pesos base y se cuantizó a Q8_0. La arquitectura subyacente es la de FunctionGemma 270M, un transformer pequeño de la familia Gemma adaptado por Google para tareas de función; no se proporcionan más detalles sobre capas, dimensión oculta o mecanismo de atención.

Los datos de entrenamiento consisten en 9.908 ejemplos, los mismos que se emplearon en kirja-gemma-4-E2B. Proceden de facturas de compra que 60 municipios finlandeses y otras entidades públicas publican como datos abiertos (CC BY 4.0 y CC0), complementados con algunos vendedores escritos a mano. No se usaron libros contables de usuarios de kirja. Se excluyeron, en la medida de lo posible, autónomos, sociedades colectivas y empresas cuyo nombre completo incluía el nombre de una persona. No se menciona el uso de RLHF o DPO.

## Capacidades

- Generación de texto en finés orientada a una tarea muy concreta: sugerir la cuenta contable de gasto de una compra a partir de un plan contable proporcionado en el prompt.
- Respuesta restringida a números de cuenta del plan contable: el sistema de kirja limita la generación a los números válidos y calcula la confianza a partir de sus probabilidades.
- No soporta tool calling ni function calling (el autor indica explícitamente que no fue entrenado para llamar a funciones).
- No se documentan capacidades de agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al finés.
- Ejecución local y sin conexión mediante llama.cpp.

## Casos de uso

- Clasificación de gastos en software de contabilidad local: kirja envía al modelo el plan contable y la descripción de la compra, y el modelo devuelve el número de cuenta; la aplicación solo muestra sugerencias con confianza de al menos el 95 %, lo que reduce la carga de revisión manual.
- Asistencia a pequeñas empresas finlandesas en la categorización de facturas: el modelo sugiere la cuenta de gasto a partir del vendedor y del concepto de la compra, y el usuario confirma o corrige.
- Automatización de la entrada de facturas en flujos contables: integrado en un pipeline que extrae el texto de la factura y consulta al modelo para proponer la cuenta, con revisión humana posterior.
- Aplicaciones de escritorio sin conexión: al ocupar unos 0,5 GB de memoria y funcionar con llama.cpp, puede desplegarse en portátiles y equipos de oficina sin GPU dedicada ni conexión a internet.
- Demostración de ajuste fino de modelos pequeños para dominios específicos: sirve como referencia para adaptar FunctionGemma 270M a otras tareas de clasificación restringida mediante LoRA.
- Prototipado de asistentes contables para el sector público finlandés: los datos de entrenamiento provienen de compras de municipios y entidades públicas, por lo que el modelo está especialmente alineado con ese tipo de compras.
- Evaluación comparativa de modelos pequeños frente a modelos mayores (kirja-gemma-4-E2B) en tareas de clasificación contable con restricciones de memoria.

## Benchmarks y rendimiento

El autor publica resultados sobre 99 vendedores finlandeses no incluidos en los datos de entrenamiento, consultados una vez cada uno con los planes contables propios de kirja:

| Metrica | Este modelo | kirja-gemma-4-E2B |
|---|---|---|
| Cuenta correcta | 68 de 99 | 80 de 99 |
| Confianza de al menos 90 % | 41, de las cuales 39 correctas | 51, todas correctas |
| Confianza de al menos 95 % | 30, todas correctas | 42, todas correctas |

Además, con 117 vendedores de validación, 39 de 40 sugerencias fueron correctas en el umbral del 95 %. kirja solo muestra sugerencias a partir de una confianza del 95 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria estimada para inferencia: aproximadamente 0,5 GB con la cuantización Q8_0 publicada.
- GPU recomendadas: no se especifican; por su tamaño, el modelo puede ejecutarse en CPU sin GPU dedicada.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de VRAM; también en CPU.
- Opciones de despliegue: llama.cpp (mencionado por el autor), y cualquier runtime compatible con GGUF (por ejemplo, Ollama o servidores basados en llama.cpp); no se documentan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kirja-functiongemma-270m-GGUF | 268.098.176 | No disponible | 68 de 99 cuentas correctas | Gemma | GGUF en Hugging Face |
| kirja-gemma-4-E2B-GGUF | No disponible (familia Gemma 4 E2B) | No disponible | 80 de 99 cuentas correctas | Gemma | GGUF en Hugging Face |
| google/functiongemma-270m-it | 268.098.176 (aprox.) | No disponible | No evaluado en esta tarea | Gemma | Modelo base en Hugging Face |

El modelo base `google/functiongemma-270m-it` no está afinado para contabilidad finlandesa, por lo que no se dispone de resultados comparables en esta tarea. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La evaluación es pequeña (99 vendedores) y procede del sector público, igual que los datos de entrenamiento; en pequeñas empresas se esperan resultados peores.
- No fue entrenado para combustible, formación, sanidad, nóminas, impuestos ni compras del extranjero.
- El modelo siempre devuelve una cuenta: nunca indica que no lo sabe, por lo que es imprescindible usar la confianza y la revisión humana.
- No fue entrenado para llamar a funciones, a pesar de estar basado en FunctionGemma.
- Restricciones de licencia: se aplican los Gemma Terms of Use y la Prohibited Use Policy de Google a cualquier uso o redistribución; los pesos fueron modificados (ajuste fino y cuantización) y Google no los ha revisado ni respaldado.
- Los datos de entrenamiento fueron modificados respecto a los datos abiertos originales; los créditos y licencias figuran en CREDITS.md.
- El modelo solo está orientado al finés y a un dominio contable muy específico.
- Posible sesgo derivado de los datos de compras de entidades públicas finlandesas.

## Enlaces

- Hugging Face: https://huggingface.co/kirjanpito/kirja-functiongemma-270m-GGUF
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Copia de Unsloth del modelo base: https://huggingface.co/unsloth/functiongemma-270m-it
- Proyecto kirja: https://github.com/codemasteroy/kirja
- Modelo alternativo kirja-gemma-4-E2B: https://huggingface.co/kirjanpito/kirja-gemma-4-E2B-GGUF
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
