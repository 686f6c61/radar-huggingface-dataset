# bisectgroup/NovoMolGen_qwen3_12m_smiles_atomwise_c570092f

## Resumen

NovoMolGen_qwen3_12m_smiles_atomwise_c570092f es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo generativo de moleculas que operan sobre representaciones SMILES con tokenizacion atomwise, construido sobre una arquitectura derivada de Qwen3 (transformer decoder-only) y entrenado bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization).

Con 11.847.616 parametros totales y una dimension de modelo (d_model) de 256, es un modelo muy compacto disenado para generacion de texto especializado en quimica, no para proposito general. Su relevancia practica radica en que permite tareas de generacion y diseno molecular en entornos con recursos muy limitados, y en que implementa un esquema de escalado de logits especifico de muP que debe respetarse para una inferencia correcta.

El checkpoint se publica bajo licencia Apache 2.0, con pesos en formato safetensors y compatibilidad con la libreria transformers y con text-generation-inference. Su uso esta orientado a pipelines de generacion molecular, filtrado de moleculas y exploracion de espacio quimico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de Qwen3, entrenada con muP (maximal-update parameterization) |
| Parametros totales | 11.847.616 (11,85 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors; compatibilidad con cuantizaciones GGUF/INT8 no documentada) |
| Idiomas soportados | No disponible (modelo especializado en SMILES, no en lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 256 |
| Factor de escalado de logits (muP) | 1.5 (384 / 256) |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only de tipo causal, pero se ha entrenado bajo parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384. Esta parametrizacion hace que el escalado de los logits de salida dependa de la dimension del modelo: logits = raw_logits * (384.0 / d_model). Para este checkpoint, con d_model = 256, el multiplicador es 1.5.

Este detalle es critico: la model card advierte explicitamente de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP, porque la temperatura efectiva de los logits seria incorrecta en cualquier anchura distinta de 384. La forma recomendada de carga es mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado de lectura muP.

El modelo esta especializado en representaciones SMILES con tokenizacion atomwise (tokenizacion a nivel de atomo) para generacion molecular. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otros ajustes por preferencia. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto especializado en quimica: produccion de cadenas SMILES validas orientadas a generacion molecular.
- Tokenizacion atomwise sobre SMILES, adecuada para tareas de diseno de moleculas.
- Generacion autoregresiva causal (pipeline text-generation).
- Compatibilidad con transformers y text-generation-inference (endpoints_compatible).
- Carga con escalado muP correcto mediante load_novomolgen.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documenta capacidad multilingue de lenguaje natural ni capacidades de vision o audio.

## Casos de uso

- Generacion de moleculas candidatas: el modelo puede muestrear cadenas SMILES para generar bibliotecas de moleculas sinteticas que despues se filtran con criterios de validez quimica y propiedades deseadas (por ejemplo, reglas de Lipinski).
- Exploracion de espacio quimico en entornos con recursos muy limitados: con solo 11,85 M de parametros, puede ejecutarse en CPU o en GPUs de gama baja para experimentos rapidos de generacion molecular.
- Filtrado y priorizacion de compuestos: integrado en un pipeline que genera candidatos y los evalua con herramientas externas de quimioinformatica (RDKit, Open Babel) para descartar moleculas invalidas o no sintetizables.
- Prototipado de modelos de lenguaje quimico: sirve como punto de partida o baseline en investigacion sobre modelado generativo de moleculas y tokenizacion atomwise.
- Aumento de datos en quimica computacional: generacion de moleculas sinteticas para ampliar conjuntos de datos de entrenamiento en tareas de prediccion de propiedades.
- Docencia y experimentacion academica: modelo pequeno y de licencia permisiva (Apache 2.0) adecuado para ensenar conceptos de modelos generativos aplicados a quimica sin requerir infraestructura pesada.
- Integracion en servicios de generacion via text-generation-inference: al ser endpoints_compatible, puede desplegarse como endpoint de generacion de texto especializado en SMILES.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 11,85 M de parametros, los pesos en FP32 ocupan aproximadamente 47 MB y en FP16 aproximadamente 24 MB; el consumo total dependera del contexto y del framework.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (con load_novomolgen para el escalado muP), text-generation-inference (endpoints_compatible). No se documenta soporte para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de una lista de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia de categoria, se trata de un modelo de lenguaje quimico especializado de ~12 M de parametros, muy por debajo en tamano de los modelos de lenguaje generales de miles de millones de parametros; cualquier comparacion con estos ultimos no seria homogenea. Dato no disponible para alternativas concretas de la misma familia.

## Limitaciones y advertencias

- Escalado muP obligatorio: no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP (1.5 para d_model = 256); de lo contrario la temperatura efectiva de los logits sera incorrecta. Cargar siempre mediante load_novomolgen.
- Riesgo de alucinacion quimica: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; es necesario validar la salida con herramientas de quimioinformatica.
- Sesgos conocidos: no disponibles; no se documenta la composicion del dataset de entrenamiento.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el modelo esta especializado en SMILES y no en lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- Caveat de produccion: al ser un modelo muy pequeno y especializado, no debe usarse como generador de texto general ni como sustituto de modelos de lenguaje de mayor escala; su uso previsto es la generacion molecular.
- No se documenta soporte de cuantizacion ni de despliegue en motores como llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_12m_smiles_atomwise_c570092f
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
