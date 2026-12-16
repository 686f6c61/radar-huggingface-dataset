# bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_9382092d

## Resumen

NovoMolGen_qwen3_157m_smiles_gpe_9382092d es un checkpoint de un modelo de lenguaje químico ("chemical language model") de tipo causal, entrenado sobre representaciones SMILES para generacion de moleculas. Lo publica el grupo bisectgroup bajo la familia NovoMolGen, y utiliza como backbone una arquitectura Qwen3 de aproximadamente 159 millones de parametros. El modelo esta pensado para tareas de generacion molecular en quimica computacional y drug discovery, donde los SMILES actuan como "lenguaje" del dominio.

Un aspecto tecnico critico es que el modelo se entreno bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, de modo que para este checkpoint (`d_model = 768`) el multiplicador de readout es `logit_mult = 384/768 = 0.5`. Esto implica que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el factor muP, ya que la temperatura efectiva de los logits seria incorrecta. El autor proporciona una funcion `load_novomolgen` que instala el hook de escalado automaticamente.

El modelo es relevante porque los modelos de lenguaje quimicos especializados en SMILES permiten generar, completar y filtrar moleculas candidatas de forma masiva, integrándose en pipelines de diseno de farmacos y materiales. Su licencia Apache 2.0 facilita el uso comercial y la modificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (backbone) con parametrizacion muP |
| Parametros totales | 158.906.112 (~159 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio SMILES, no lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea un backbone transformer causal de la familia Qwen3 con `d_model = 768` y aproximadamente 159 millones de parametros. Se entreno bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros de entrenamiento entre anchuras de modelo y que exige aplicar un multiplicador de readout (`logits = raw_logits * (384 / d_model)`) en inferencia para preservar la temperatura efectiva. Para este checkpoint el multiplicador es 0.5.

Los datos de entrenamiento, el numero de tokens, la composicion del dataset y si hubo etapas de RLHF o DPO no estan disponibles en la informacion proporcionada. El nombre del checkpoint indica que se entreno sobre SMILES (representaciones lineales de moleculas) con alguna variante identificada como "gpe" y un identificador de run `9382092d`, pero no se detalla el significado de esa nomenclatura.

## Capacidades

- Generacion de texto en el dominio quimico: produce cadenas SMILES validas o plausibles de moleculas.
- Modelado de lenguaje causal sobre secuencias SMILES (autocompletado, continuacion y muestreo de moleculas).
- Especializacion en generacion molecular ("molecular-generation") para quimica computacional.
- Integracion con el ecosistema transformers (`text-generation`, `text-generation-inference`, endpoints compatibles).
- Soporte de tool calling, agentes, vision, audio, razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues en lenguaje natural: no disponible; el dominio es SMILES.

## Casos de uso

- Generacion masiva de moleculas candidatas: muestrear SMILES desde el modelo para construir librerias virtuales que luego se filtran por propiedades fisicoquimicas o docking, aprovechando que el modelo modela la distribucion de SMILES validos.
- Completado de fragmentos moleculares: dado un esqueleto o subestructura SMILES parcial, usar el modelo para completar el resto de la molecula, util en diseno basado en fragmentos.
- Prior quimico en generacion guiada: usar el modelo como distribucion previa en pipelines de optimizacion (por ejemplo, generacion guiada por recompensa o RL) para proponer moleculas con propiedades objetivo.
- Filtrado y puntuacion de SMILES: calcular la verosimilitud de moleculas generadas por otros metodos para descartar cadenas invalidas o improbables antes de costosas evaluaciones.
- Aumento de datos en quimioinformatica: generar variantes de SMILES para entrenar o aumentar modelos downstream de prediccion de propiedades.
- Prototipado rapido en investigacion: al ser un modelo de ~159 M de parametros, permite iterar rapidamente en experimentos de generacion molecular en una sola GPU consumer.
- Integracion en servicios de generacion: desplegarlo detras de una API compatible con text-generation-inference para exponer generacion de SMILES a aplicaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint tiene ~159 M de parametros; en fp32 serian ~0,64 GB de pesos, en fp16/bf16 ~0,32 GB, mas overhead de activaciones y cache KV. El tamano del repo (5,7 GB) sugiere que incluye pesos en precision completa y/u otros artefactos, pero no se detalla.
- GPU recomendadas: cualquier GPU con al menos ~2-4 GB de VRAM libre es suficiente; no requiere A100/H100. Cabe en RTX 3060, RTX 4060, RTX 4090 y GPUs consumer similares.
- Cabe en GPU consumer: si, con holgura, dado el tamano de ~159 M de parametros.
- Opciones de despliegue: transformers (via `load_novomolgen` del autor), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente llama.cpp/Ollama si se convierte a GGUF (no documentado).
- Latencia y throughput estimados: no disponibles.
- Advertencia de despliegue: es obligatorio cargar con `load_novomolgen` (o aplicar manualmente `logit_mult = 0.5`) para no distorsionar la temperatura de muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_gpe_9382092d | ~159 M | no disponible | Apache 2.0 | Backbone Qwen3, muP, dominio SMILES |
| Modelos quimicos SMILES de ~100-200 M (p. ej. ChemGPT, MolGPT) | ~100-200 M | no disponible | variable | No se dispone de datos comparativos en la informacion proporcionada |
| Qwen3 generalista de ~0,6 B | ~600 M | no disponible | Apache 2.0 | No especializado en SMILES |

No se dispone de comparativas cuantitativas publicadas en la informacion proporcionada; la comparativa anterior es orientativa y no debe interpretarse como medicion de rendimiento.

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos o quimicamente inestables: todo modelo generativo de SMILES requiere validacion con herramientas de quimioinformatica (RDKit) antes de uso real.
- Sesgos hacia la distribucion quimica del dataset de entrenamiento: puede infrarrepresentar clases de moleculas poco frecuentes.
- Requisito critico de muP: muestrear con `AutoModelForCausalLM` sin aplicar `logit_mult = 0.5` produce temperaturas efectivas incorrectas y muestras degradadas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del backbone Qwen3 y de los datos de entrenamiento (no detallados).
- Longitud de contexto, idiomas y datos de entrenamiento no disponibles: dificulta evaluar el alcance real del modelo.
- Modelo pequeno (~159 M): capacidad limitada para tareas fuera del dominio SMILES; no debe usarse como modelo de proposito general.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad de generacion en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_9382092d
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, repos, demos) adicionales.
