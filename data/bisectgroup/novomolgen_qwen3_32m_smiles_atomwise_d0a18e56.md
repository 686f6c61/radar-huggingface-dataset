# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_d0a18e56

## Resumen

NovoMolGen_qwen3_32m_smiles_atomwise_d0a18e56 es un checkpoint preentrenado de un modelo de lenguaje quimico basado en la arquitectura Qwen3, desarrollado por bisectgroup dentro del proyecto NovoMolGen. Con 31.928.064 parametros totales y una anchura de modelo (`d_model`) de 384, esta orientado a la generacion de moleculas representadas como cadenas SMILES, un formato textual estandar para describir estructuras quimicas.

El modelo se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros de forma estable entre distintos tamanos de modelo. El sufijo "atomwise" sugiere un esquema de tokenizacion o modelado a nivel de atomo sobre SMILES, y "smiles" confirma el dominio de representacion molecular textual.

Es relevante para investigadores en quimica computacional y drug discovery que necesitan modelos generativos ligeros y desplegables en infraestructura modesta, distribuidos con licencia Apache 2.0 y compatibles con el ecosistema transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), entrenado con muP |
| Parametros totales | 31.928.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: SMILES quimicos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 de tipo transformer decoder-only con `d_model = 384`, lo que corresponde a un checkpoint pequeno (aproximadamente 32M de parametros). El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, aplicando un multiplicador de readout `logit_mult = 384 / d_model`. Para este checkpoint concreto, `d_model` coincide con `d_base`, por lo que el multiplicador efectivo es 1.

La model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de readout muP, ya que en anchuras distintas de 384 la temperatura efectiva de los logits seria incorrecta. El flujo recomendado es cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado de readout. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente cadenas SMILES que representan moleculas.
- Modelado a nivel de atomo sobre representaciones SMILES (segun el sufijo "atomwise").
- Generacion autoregresiva condicionada por prefijos o prompts en formato SMILES.
- Compatible con el pipeline `text-generation` de transformers y con text-generation-inference.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el dominio es quimico, no linguistico general.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: el modelo puede muestrear cadenas SMILES validas condicionadas por un prompt, sirviendo como generador ligero en pipelines de cribado virtual donde se requiere generar grandes volumenes de candidatos con bajo coste computacional.
- Aumento de datos quimicos: al ser un modelo de 32M de parametros, puede generar variantes de moleculas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, toxicidad) en entornos con recursos limitados.
- Exploracion de espacio quimico en investigacion academica: investigadores pueden ejecutar el modelo en una unica GPU consumer para estudiar la distribucion aprendida sobre SMILES y comparar esquemas de tokenizacion atomwise frente a alternativas.
- Fine-tuning especifico de dominio: el checkpoint preentrenado y la licencia Apache 2.0 permiten ajustarlo a familias quimicas concretas (por ejemplo, compuestos con scaffolds especificos) partiendo de un modelo ya expuesto a SMILES.
- Servicio de generacion via text-generation-inference: el tag `text-generation-inference` y `endpoints_compatible` permiten desplegarlo como endpoint HTTP para integrarlo en aplicaciones web de quimica computacional.
- Prototipado de modelos muP: al estar entrenado con muP y `d_base = 384`, sirve como referencia para validar la transferencia de hiperparametros a anchuras mayores dentro de la misma familia NovoMolGen.
- Filtrado y priorizacion en pipelines de sintesis: combinado con validadores de SMILES (RDKit), el modelo puede proponer estructuras que luego se filtran por reglas de validez y propiedades fisicoquimicas antes de pasar a etapas de sintesis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 128 MB solo para pesos (32M parametros x 4 bytes), mas overhead de activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU consumer.
- En fp16/bf16: aproximadamente 64 MB de pesos, mas overhead.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una GPU integrada con suficiente memoria compartida pueden ejecutarlo.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas.
- Opciones de despliegue: transformers (via `load_novomolgen`), text-generation-inference (segun tags), endpoints compatibles. No se menciona soporte explicito de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_atomwise (este) | 31,9M | no disponible | SMILES / quimica | Apache 2.0 | Hugging Face |
| Qwen3 base (tamano equivalente) | ~32M (segun variante) | no disponible | texto general | Apache 2.0 | Hugging Face |
| Otros modelos de generacion molecular (p. ej. ChemGPT, MolGPT) | no disponible en esta ficha | no disponible | SMILES | variable | Hugging Face / repos academicos |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, licencia y dominio.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de readout `logit_mult = 384 / d_model`. Aunque en este checkpoint el multiplicador es 1, el flujo correcto es cargar mediante `load_novomolgen` para garantizar compatibilidad si se reescala.
- **Validez de SMILES**: como todo modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o quimicamente improbables; es necesario validar con herramientas como RDKit antes de uso en produccion.
- **Riesgo de alucinacion quimica**: el modelo puede generar moleculas que no corresponden a compuestos sintetizables o estables; no debe usarse como unica fuente de decision en pipelines de sintesis.
- **Contexto e idiomas**: no se dispone de informacion sobre la longitud de contexto ni sobre capacidades multilingues; el dominio es exclusivamente quimico.
- **Licencia**: Apache 2.0 permite uso comercial, modificacion y redistribucion, con las obligaciones habituales de atribucion y aviso de cambios.
- **Tamano reducido**: con ~32M de parametros, la capacidad de modelado de dependencias largas en SMILES o de familias quimicas complejas es limitada en comparacion con modelos de mayor escala.
- **Datos de entrenamiento no documentados**: no se especifica el dataset, el numero de tokens ni el proceso de alineacion, lo que dificulta evaluar sesgos y cobertura quimica.
- **Sin benchmarks publicados**: no hay metricas de validez, unicidad, novedad ni propiedades objetivo en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_d0a18e56
- Repositorio del proyecto NovoMolGen: no disponible en la informacion proporcionada.
- Paper: no disponible en la informacion proporcionada.
- Blog o demo: no disponible en la informacion proporcionada.
