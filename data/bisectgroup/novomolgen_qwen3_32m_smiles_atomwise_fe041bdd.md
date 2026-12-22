# bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_fe041bdd

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado basado en la arquitectura Qwen3, desarrollado por bisectgroup. Con 31,9 millones de parametros, esta especializado en generacion de moleculas representadas como cadenas SMILES, lo que lo convierte en una herramienta de dominio especifico para tareas de diseno molecular y quimica computacional.

El modelo se entrena bajo la parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, lo que permite escalar hiperparametros entre distintas anchuras del modelo. Para este checkpoint concreto (`d_model = 384`), el multiplicador de lectura muP es 1, por lo que no requiere ajuste adicional en la salida de logits.

Su relevancia radica en ser un checkpoint pequeno y ligero (31,9 M de parametros) que puede ejecutarse en hardware muy modesto, orientado a pipelines de generacion molecular atomwise con licencia Apache 2.0, lo que facilita su integracion en flujos de descubrimiento de farmacos y materiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) con parametrizacion muP |
| Parametros totales | 31.928.064 (aproximadamente 31,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only de tipo causal, adaptado al dominio de la quimica mediante generacion de cadenas SMILES en modo atomwise. La anchura del modelo es `d_model = 384`, coherente con la anchura base de muP (`d_base = 384`), lo que implica que el multiplicador de lectura muP (`logit_mult = 384 / d_model`) es igual a 1 en este checkpoint.

El entrenamiento se realiza bajo maximal-update parameterization (muP), una tecnica que permite transferir hiperparametros optimos entre modelos de distinta anchura. El sufijo `fe041bdd` del identificador corresponde a un hash de configuracion o experimento del autor. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset quimico ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en notacion SMILES mediante decodificacion autoregresiva atomwise.
- Modelado de lenguaje causal sobre secuencias quimicas.
- Integracion con la libreria `transformers` (pipeline `text-generation`).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Carga mediante la utilidad `load_novomolgen`, que instala automaticamente el hook de escalado muP en la lectura de logits.
- No dispone de capacidades de vision, audio, tool calling ni agentes multi-paso.
- Capacidades multilingues: no aplicables (dominio quimico, no lenguaje natural).

## Casos de uso

- Generacion de candidatos moleculares en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su especializacion atomwise para producir estructuras quimicamente plausibles.
- Aumento de datos en pipelines de quimica computacional: genera moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades (ADMET, solubilidad, toxicidad).
- Exploracion de espacio quimico en diseno de materiales: sirve para proponer estructuras novedosas en tareas de optimizacion de materiales con propiedades objetivo.
- Integracion en pipelines de generacion guiada: al ser un modelo causal pequeno, puede combinarse con filtros o modelos de recompensa para busqueda molecular dirigida.
- Prototipado rapido en entornos con recursos limitados: sus 31,9 M de parametros permiten ejecutar inferencia en CPU o GPU consumer para experimentacion temprana.
- Servicio de generacion molecular via TGI: su compatibilidad con text-generation-inference permite desplegarlo como endpoint HTTP para aplicaciones de quimica asistida por IA.
- Fine-tuning especifico de dominio: el checkpoint preentrenado puede ajustarse a familias quimicas concretas (peptidos, polimeros, etc.) con datasets reducidos gracias a su tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 128 MB en fp32, 64 MB en fp16/bf16, y menos de 40 MB en cuantizacion de 8 bits (31,9 M de parametros).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe holgadamente en cualquier GPU consumer, incluso en GPUs integradas o en CPU.
- Opciones de despliegue: `transformers` con `load_novomolgen` (requerido para el escalado muP), text-generation-inference y endpoints compatibles. No se documenta soporte para llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen qwen3 32m | 31,9 M | no disponible | Quimica (SMILES) | Apache 2.0 | Hugging Face |
| Modelos Qwen3 base de 32 M | aproximadamente 32 M | no disponible | Lenguaje general | Apache 2.0 | Hugging Face |
| Otros modelos de generacion molecular (p. ej. ChemGPT, MolGPT) | no disponible | no disponible | Quimica (SMILES) | variable | Hugging Face / repos academicos |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada. La principal diferencia frente a modelos Qwen3 base es la especializacion en quimica y el entrenamiento bajo muP con utilidades de carga especificas (`load_novomolgen`).

## Limitaciones y advertencias

- Requiere aplicar el multiplicador de lectura muP (`logit_mult = 384 / d_model`). Aunque en este checkpoint es 1, no se debe muestrear directamente con `AutoModelForCausalLM` sin usar `load_novomolgen`, ya que otros checkpoints de la familia con distinta anchura tendrian temperaturas efectivas incorrectas.
- Riesgo de alucinacion quimica: como modelo generativo, puede producir cadenas SMILES sintacticamente invalidas o moleculas quimicamente inestables; es necesario validar con herramientas de quimioinformatica (RDKit, etc.).
- No se documentan sesgos especificos, pero el modelo refleja la distribucion del dataset de entrenamiento, no disponible publicamente.
- Limitaciones de idioma: no es un modelo de lenguaje natural; su uso fuera del dominio quimico no esta soportado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del dataset de entrenamiento (no documentadas).
- Caveat para produccion: el modelo tiene solo 9 descargas y 0 likes en el Hub, lo que sugiere un checkpoint reciente o poco validado por la comunidad; se recomienda evaluacion propia antes de uso en produccion.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de pipelines que requieran secuencias largas.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_atomwise_fe041bdd
- Repositorio del autor en Hugging Face: https://huggingface.co/bisectgroup
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
