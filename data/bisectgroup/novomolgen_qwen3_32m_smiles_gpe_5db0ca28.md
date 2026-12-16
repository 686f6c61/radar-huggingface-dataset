# bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_5db0ca28

## Resumen

NovoMolGen_qwen3_32m_smiles_gpe_5db0ca28 es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup, orientado a la generacion de moleculas representadas en formato SMILES. Se trata de un modelo de 32,26 millones de parametros con arquitectura basada en Qwen3 (transformer decoder-only), entrenado bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que coincide con la anchura del modelo (`d_model = 384`).

El modelo resuelve el problema de generar representaciones SMILES validas de moleculas mediante generacion autoregresiva de texto, una tarea fundamental en diseno de farmacos y quimica computacional. Su relevancia actual radica en que demuestra la aplicacion de tecnicas modernas de escalado de hiperparametros (muP) a dominios cientificos especializados, permitiendo entrenar modelos de distintos tamanos con los mismos hiperparametros y transferir configuraciones de forma consistente.

El checkpoint tiene un tamano de repositorio de 1,4 GB en formato safetensors y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de investigacion y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 32.260.992 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de la familia Qwen3 con 32,26 millones de parametros y anchura de modelo `d_model = 384`. El entrenamiento se realiza bajo parametrizacion muP con anchura base `d_base = 384`, lo que implica que la lectura de logits debe escalarse mediante el factor `logit_mult = 384 / d_model`. En este checkpoint concreto, dado que `d_model = 384`, el multiplicador resultante es 1, aunque el autor advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, ya que en anchuras distintas de 384 la temperatura efectiva de los logits seria incorrecta. La forma recomendada de carga es mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado muP.

El modelo esta especializado en generacion de moleculas en notacion SMILES, probablemente entrenado sobre un corpus de cadenas SMILES de bases de datos quimicas (el sufijo `gpe` y el identificador `5db0ca28` sugieren un dataset o configuracion concreta de preentrenamiento, aunque no se detalla la composicion del dataset ni el numero de tokens de entrenamiento). No se dispone de informacion sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generacion autoregresiva de cadenas SMILES que representan moleculas quimicas.
- Modelado de lenguaje especializado en el dominio quimico (vocabulario y distribuciones adaptadas a notacion SMILES).
- Preentrenamiento base (checkpoint pretrained), no ajustado para instrucciones ni conversacion.
- Compatibilidad con la libreria `transformers` y con `text-generation-inference` (tags del Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no aplica; el dominio es notacion SMILES, no lenguaje natural.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES que luego se filtran por propiedades fisicoquimicas (Lipinski, QED, SA score) y se validan mediante RDKit para sintetizar candidatos en etapas tempranas de screening virtual.
- Aumento de datos para modelos predictivos de propiedades: generar moleculas sinteticas validas en SMILES para ampliar datasets de entrenamiento de modelos de prediccion de toxicidad, solubilidad o actividad biologica.
- Exploracion de espacio quimico en investigacion academica: muestrear moleculas fuera de las bases de datos conocidas (ChEMBL, ZINC) para estudiar regiones inexploradas del espacio quimico.
- Integracion en pipelines de CI/CD de quimica computacional: al ser un modelo pequeno (32M) en safetensors y compatible con TGI, puede desplegarse como servicio de generacion de moleculas para pruebas automatizadas de validez sintactica SMILES.
- Filtrado y priorizacion en generacion de librerias combinatorias: usar el modelo para proponer moleculas dentro de restricciones de scaffolds o fragmentos, reduciendo el coste de enumeracion exhaustiva.
- Fine-tuning para tareas especificas de quimica medicinal: al ser un checkpoint preentrenado bajo Apache 2.0, sirve como base para ajuste supervisado en tareas como generacion condicionada a dianas, optimizacion multiobjetivo o generacion de analogos de moleculas activas.
- Investigacion en escalado muP: el modelo es un caso de estudio para validar tecnicas de transferencia de hiperparametros entre anchuras en dominios cientificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 130 MB para los pesos (32,26M parametros x 4 bytes), mas overhead de activaciones y KV cache; en la practica cabe en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: aproximadamente 65 MB para pesos.
- VRAM estimada en cuantizacion int8: aproximadamente 33 MB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien cabe en CPU para inferencia de baja latencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (carga mediante `load_novomolgen`), `text-generation-inference` (tag `text-generation-inference`), endpoints compatibles del Hub. No se documenta soporte explicito de llama.cpp, Ollama o vLLM, aunque al ser safetensors y transformers es probable que se pueda convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia cualitativa, existen otros modelos de lenguaje quimico para generacion de SMILES (por ejemplo, ChemGPT, MolGPT o modelos basados en GPT-2 adaptados a quimica), pero no se dispone de sus especificaciones verificadas en esta ficha, por lo que la comparativa cuantitativa queda como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_smiles_gpe_5db0ca28 | 32,26M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de generacion SMILES | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint preentrenado base, no ajustado para instrucciones ni para conversacion; no debe esperarse comportamiento de asistente.
- Riesgo de generar cadenas SMILES sintacticamente invalidas o quimicamente inestables; se recomienda validacion con RDKit antes de cualquier uso en produccion.
- El escalado muP de logits es critico: muestrear directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / d_model` produce temperaturas efectivas incorrectas en anchuras distintas de 384. En este checkpoint concreto `logit_mult = 1`, pero el autor advierte explicitamente de no saltarse el hook de `load_novomolgen`.
- No se documentan sesgos conocidos ni composicion del dataset de entrenamiento, por lo que el sesgo hacia ciertas familias quimicas (por ejemplo, farmacos pequenos) no puede descartarse.
- No se documenta la longitud de contexto soportada, lo que limita el diseno de prompts largos o generacion de moleculas grandes (macromoleculas, peptidos).
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y sin documentacion sobre datos de entrenamiento, lo que puede afectar a la trazabilidad regulatoria en entornos farmaceuticos.
- El numero de descargas y likes en el Hub es 0 en el momento de la consulta, lo que sugiere un modelo reciente o poco adoptado; la comunidad y el soporte son limitados.
- El repo ocupa 1,4 GB pese a los 32M de parametros, lo que sugiere pesos en precision alta o artefactos adicionales; conviene revisar el contenido del repositorio antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_5db0ca28
