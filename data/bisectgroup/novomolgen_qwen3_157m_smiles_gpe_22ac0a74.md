# bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_22ac0a74

## Resumen

NovoMolGen_qwen3_157m_smiles_gpe_22ac0a74 es un checkpoint preentrenado de un modelo de lenguaje quimico (chemical language model) desarrollado por bisectgroup, construido sobre la arquitectura Qwen3 y especializado en generacion de moleculas representadas como cadenas SMILES. El modelo forma parte de la familia NovoMolGen, orientada a tareas de generacion molecular en el ambito de la quimica computacional y el descubrimiento de farmacos.

Con 158.906.112 parametros totales (aproximadamente 157M segun el nombre del checkpoint) y un tamano de repositorio de 0,6 GB, se trata de un modelo compacto disenado para ejecutarse en hardware modesto. El checkpoint ha sido entrenado bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que introduce un requisito tecnico critico: la escala de lectura de logits debe aplicarse mediante un multiplicador logit_mult = 384 / d_model = 0,5 para este modelo concreto (d_model = 768).

Su relevancia actual radica en la aplicacion de arquitecturas transformer modernas (Qwen3) a dominios cientificos especializados, ofreciendo una alternativa ligera y de licencia permisiva (Apache 2.0) para pipelines de generacion molecular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (decoder-only, text-generation) |
| Parametros totales | 158.906.112 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (dominio: cadenas SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3 en configuracion decoder-only para generacion de texto, adaptada al dominio de la quimica mediante entrenamiento sobre representaciones SMILES de moleculas. El checkpoint se ha entrenado bajo maximal-update parameterization (muP) con anchura base d_base = 384, una tecnica que permite transferir hiperparametros optimos entre modelos de distinto tamano.

Para este checkpoint concreto, d_model = 768, por lo que el multiplicador de lectura de logits es logit_mult = 384 / 768 = 0,5. Este detalle es critico: cargar el modelo directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador produce logits con temperatura efectiva incorrecta. El autor recomienda cargar siempre mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto especializada en cadenas SMILES para representacion de moleculas.
- Generacion molecular condicionada (el sufijo "gpe" del checkpoint sugiere generacion guiada o property-conditioned, aunque no se detalla en la model card).
- Inferencia compatible con la libreria transformers y con text-generation-inference (endpoints_compatible).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (dominio tecnico SMILES).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo produce cadenas SMILES validas que pueden filtrarse posteriormente con herramientas de quimioinformatica (RDKit) para evaluar propiedades drug-like.
- Aumento de datos para entrenamiento de modelos predictivos: generar librerias sinteticas de moleculas para ampliar datasets quimicos escasos.
- Exploracion de espacio quimico en cribado virtual: muestrear moleculas diversas antes de aplicar docking molecular o simulaciones de dinamica molecular.
- Generacion condicionada por propiedades: si el checkpoint "gpe" implementa property-guided generation, puede usarse para proponer moleculas con valores objetivo de solubilidad, lipofilia o afinidad.
- Prototipado rapido en entornos de investigacion con recursos limitados: sus 157M parametros permiten ejecucion en GPU consumer, facilitando iteracion en laboratorios academicos.
- Integracion en pipelines de optimizacion molecular: combinado con algoritmos geneticos o Bayesian optimization, el modelo actua como generador de mutaciones quimicas.
- Validacion de hipotesis en quimica computacional: generar analogos estructurales de compuestos conocidos para estudiar relaciones estructura-actividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 0,3-0,4 GB para pesos, mas overhead de activaciones y KV cache (estimacion orientativa, no confirmada por el autor).
- VRAM estimada en cuantizacion 8-bit: aproximadamente 0,2 GB; en 4-bit: aproximadamente 0,1 GB (estimaciones teoricas; no se confirma soporte de cuantizacion en la model card).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4090, A100, H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna.
- Opciones de despliegue: transformers (carga via `load_novomolgen`), text-generation-inference (endpoints_compatible). No se confirma soporte de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_gpe | 158,9M | No disponible | Apache 2.0 | Hugging Face |
| Modelos quimicos tipo ChemGPT / MolGPT | Tipicamente 10M-100M | No disponible | Variable | Hugging Face / repos academicos |
| Modelos generalistas Qwen3 pequenos | ~0,6B-1,7B | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo publicados para establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Requisito critico de muP: no muestrear con `AutoModelForCausalLM` directamente; es obligatorio aplicar logit_mult = 0,5 o cargar via `load_novomolgen`, de lo contrario la temperatura efectiva sera incorrecta.
- Riesgo de alucinacion quimica: como modelo generativo de SMILES, puede producir cadenas sintacticamente validas pero quimicamente inestables o inviables; se requiere validacion con RDKit y filtros de propiedades.
- Sesgos del dataset de entrenamiento: no se documenta la composicion del corpus, por lo que puede sobrerrepresentar ciertas clases quimicas.
- Contexto maximo no especificado: se desconoce la longitud de secuencia soportada, relevante para moleculas grandes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento.
- Modelo de nicho: no es un asistente conversacional ni soporta tareas generales de NLP.
- Documentacion escasa: la model card no detalla datos de entrenamiento, benchmarks ni idiomas, lo que limita la evaluacion previa a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_gpe_22ac0a74
- No se han encontrado enlaces adicionales (papers, blogs, repositorios o demos) en la informacion proporcionada.
