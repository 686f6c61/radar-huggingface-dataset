# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_e1d8f799

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_e1d8f799 es un punto de control de un modelo de lenguaje quimico preentrenado de tipo "chemical language model", desarrollado por bisectgroup dentro del proyecto NovoMolGen. Se basa en la arquitectura Qwen3 y esta especializado en la generacion de moleculas representadas como cadenas SMILES, mediante un esquema de tokenizacion "atomwise" (token a nivel de atomo). Con 4.755.840 parametros totales, es un modelo muy pequeno pensado para tareas de generacion molecular y no para proposito general.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base d_base = 384. Para este checkpoint, con d_model = 192, la card advierte de que es obligatorio aplicar un multiplicador de lectura muP (logit_mult = 384 / d_model = 2) para que la temperatura efectiva de muestreo sea correcta; de lo contrario, los logits estarian mal escalados. Por ello, la card insiste en cargar el modelo mediante `load_novomolgen` en lugar de usar directamente `AutoModelForCausalLM`.

Su relevancia actual es limitada fuera del ambito de la quimica computacional: es un modelo de investigacion con 0 descargas y 0 likes en el Hub, publicado bajo licencia Apache 2.0, y su interes reside en servir como base para experimentos de generacion molecular de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (decoder-only, text-generation) |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3, un transformer decoder-only orientado a generacion de texto, adaptado aqui como modelo de lenguaje quimico para generar representaciones SMILES de moleculas con tokenizacion atomwise. El checkpoint tiene d_model = 192 y fue entrenado bajo parametrizacion muP con anchura base d_base = 384, lo que exige aplicar el factor de escala de lectura logit_mult = 384 / d_model = 2 en la salida de logits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La unica particularidad tecnica destacable documentada en la card es la implementacion de muP y la necesidad de cargar el modelo con `load_novomolgen` para instalar el hook de escalado de lectura correctamente.

## Capacidades

- Generacion de texto especializada en quimica: produccion de cadenas SMILES que representan moleculas.
- Generacion molecular atomwise: tokenizacion a nivel de atomo, adecuada para construir estructuras quimicas validas.
- Compatibilidad con la libreria transformers y con text-generation-inference (tags `transformers`, `text-generation`, `endpoints_compatible`).
- Soporte de pipeline `text-generation`.
- Razonamiento general, codigo, matematicas, vision o audio: no disponible (no se documentan).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidad especial: parametrizacion muP con escalado de logits obligatorio (`logit_mult = 2` para d_model = 192).

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES a partir de un prompt o prefijo, sirviendo como generador de librerias virtuales de bajo coste computacional para cribado posterior con herramientas de docking o ADMET.
- Exploracion de espacio quimico en investigacion academica: con menos de 5 millones de parametros, puede entrenarse o afinarse en una sola GPU consumer, lo que permite experimentar con tokenizacion atomwise y comparar frente a modelos de mayor tamano.
- Aumento de datos para modelos predictivos de propiedades: generar SMILES sinteticos para ampliar datasets de entrenamiento de modelos de prediccion de solubilidad, toxicidad o afinidad, siempre con validacion quimica posterior.
- Prototipado de pipelines de generacion de moleculas: integrable via transformers o TGI para validar arquitecturas y flujos de inferencia antes de escalar a modelos mayores del mismo proyecto NovoMolGen.
- Estudio de parametrizacion muP en modelos de dominio: al estar disponible el factor de escala explicito (384/d_model), es un caso practico para investigar el efecto de muP en la temperatura efectiva de muestreo.
- Generacion condicionada por prefijos quimicos: al ser un modelo autoregresivo de texto, puede completar fragmentos SMILES proporcionados como prefijo para explorar derivados de un esqueleto molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (4,76 M de parametros, aproximadamente 19 MB en fp32); el tamano del repo es de 0.3 GB, por lo que la mayor parte corresponde a ficheros auxiliares o versiones.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (via `load_novomolgen`, obligatorio para el escalado muP), text-generation-inference (tag `text-generation-inference`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se trata de un modelo de ~4,8 M de parametros basado en Qwen3, de dominio quimico y licencia Apache 2.0; no se han encontrado alternativas equivalentes con datos verificables en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de generar SMILES quimicamente invalidos: al ser un modelo de lenguaje autoregresivo, no garantiza validez quimica de las moleculas generadas; se requiere validacion con herramientas como RDKit.
- Escalado muP obligatorio: usar `AutoModelForCausalLM` directamente sin aplicar `logit_mult = 384 / d_model = 2` produce logits con temperatura efectiva incorrecta y muestreo defectuoso.
- Modelo de dominio muy restringido: no es un modelo de proposito general; no se documentan capacidades de razonamiento, codigo, matematicas ni multilingues.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto: la longitud de contexto no esta documentada.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo se distribuye sin garantias.
- Caveat de produccion: con 0 descargas y 0 likes y publicado en 2026, es un checkpoint de investigacion sin validacion externa documentada; no se recomienda su uso en produccion sin evaluacion propia.
- No se documenta el proceso de entrenamiento (datos, tokens, alineamiento), lo que dificulta evaluar su fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_e1d8f799
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
