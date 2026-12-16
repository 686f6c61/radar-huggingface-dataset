# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_c0345e5a

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_c0345e5a es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup, orientado a la generacion de moleculas representadas como cadenas SMILES. Se trata de un modelo de tipo causal (text-generation) con arquitectura Qwen3 de aproximadamente 4,76 millones de parametros y una anchura de modelo (`d_model`) de 192, lo que lo situa en la categoria de modelos muy pequenos, disenados para tareas de dominio especifico y no para proposito general.

Su relevancia tecnica radica en que ha sido entrenado bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que exige aplicar un multiplicador de lectura (`logit_mult = 384 / 192 = 2`) sobre los logits brutos para muestrear correctamente. El modelo esta publicado bajo licencia Apache 2.0 y su unico proposito documentado es la generacion molecular atomwise en formato SMILES.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer causal, text-generation) |
| Parametros totales | 4.755.840 (~4,76 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3 en configuracion causal para generacion de texto, adaptada al dominio quimico. El checkpoint corresponde a un modelo con `d_model = 192`, derivado de un esquema de entrenamiento muP con anchura base `d_base = 384`. Bajo esta parametrizacion, los logits se escalan como `logits = raw_logits * (384.0 / d_model)`, de modo que en esta variante el multiplicador de lectura es 2. El autor advierte explicitamente que no debe muestrearse con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar dicho multiplicador, ya que la temperatura efectiva de los logits seria incorrecta; la carga debe realizarse mediante `load_novomolgen`, que instala el hook de escalado de lectura automaticamente.

No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones adicionales como decodificacion especulativa o atencion lineal. El sufijo `smiles_atomwise` indica que el modelo opera a nivel de atomo sobre representaciones SMILES, pero no se detalla el procedimiento de tokenizacion ni el corpus empleado.

## Capacidades

- Generacion de moleculas en formato SMILES a nivel atomico (atomwise).
- Modelado de lenguaje causal de dominio quimico, orientado a completar o muestrear secuencias SMILES.
- No se documentan capacidades de razonamiento general, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue; el dominio es quimico y no linguistico.
- No se documenta modo de pensamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Generacion de moleculas candidatas: el modelo puede muestrear secuencias SMILES validas para su posterior filtrado y evaluacion con herramientas de quimioinformatica (por ejemplo, RDKit), como paso inicial en pipelines de descubrimiento de farmacos.
- Aumento de datos quimicos: puede generar variantes de moleculas para ampliar conjuntos de datos de entrenamiento de modelos predictivos de propiedades, siempre que las cadenas generadas se validen sintacticamente.
- Exploracion de espacios quimicos: dado un prefijo SMILES, el modelo puede completar la estructura para explorar analogos de un compuesto de referencia en tareas de optimizacion de lideres.
- Preentrenamiento base para ajuste fino: al ser un checkpoint preentrenado de ~4,76 M de parametros, sirve como punto de partida para fine-tuning en tareas quimicas especificas (prediccion de propiedades, generacion condicionada) con requisitos de computo muy bajos.
- Prototipado e investigacion en modelos muP: su tamano reducido y la documentacion explicita del escalado de lectura lo hacen adecuado para estudiar el efecto de la parametrizacion muP en modelos de dominio.
- Inferencia en entornos con recursos limitados: su huella de ~0,2 GB en el repositorio permite desplegarlo en CPU o en GPU consumer para experimentos de generacion molecular a pequena escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa ~0,2 GB en safetensors; con 4,76 M de parametros, la inferencia en precision completa cabe holgadamente en menos de 1 GB de VRAM, incluyendo buffers de activacion para contextos moderados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (carga obligatoria via `load_novomolgen` para aplicar el escalado muP); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints, aunque debe verificarse que el hook de escalado muP se aplique en dichos entornos. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de modelos comparables de generacion molecular atomwise con los que contrastar parametros, contexto, rendimiento y licencia. No disponible.

## Limitaciones y advertencias

- Riesgo critico de muestreo incorrecto: si se carga con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 2` para `d_model = 192`), la temperatura efectiva de los logits sera erronea y las moleculas generadas pueden degradarse.
- Modelo de dominio muy restringido: no es un modelo de proposito general; no debe esperarse razonamiento, codigo ni capacidades conversacionales.
- Riesgo de alucinacion quimica: como modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o moleculas quimicamente inestables; se requiere validacion con herramientas como RDKit antes de cualquier uso.
- Sesgos conocidos: no disponibles en la informacion proporcionada; dependen del corpus de entrenamiento no documentado.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el modelo no es multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no obstante, el autor no documenta el origen de los datos de entrenamiento ni posibles restricciones derivadas de los mismos.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes en el Hub y fue creado en diciembre de 2026, por lo que no existe evidencia publica de uso en produccion ni de estabilidad del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_c0345e5a
