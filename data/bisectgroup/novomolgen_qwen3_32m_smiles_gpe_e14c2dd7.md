# bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_e14c2dd7

## Resumen

NovoMolGen (`qwen3_32m_smiles_gpe_e14c2dd7`) es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, con aproximadamente 32,26 millones de parametros, especializado en la generacion de moleculas representadas en formato SMILES. El sufijo `smiles_gpe` sugiere un entrenamiento orientado a la generacion de moleculas validas mediante decodificacion guiada por gramatica o politica (GPE), aunque la model card no detalla la composicion exacta del dataset.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`. En este checkpoint concreto `d_model = 384`, por lo que el multiplicador de lectura muP es 1, pero la model card advierte explicitamente de que no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el escalado de lectura muP, ya que en anchuras distintas el logit efectivo tendria una temperatura incorrecta. La carga recomendada es mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado.

Su relevancia radica en que es un modelo pequeno (32M) y con licencia Apache 2.0, lo que permite ejecutarlo en hardware modesto y adaptarlo a tareas de diseno molecular, filtrado de compuestos o generacion condicionada en pipelines de quimioinformatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 32.260.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: SMILES quimico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3, un transformer decoder-only con atencion causal estandar. El checkpoint tiene 32,26 millones de parametros y se entrena bajo maximal-update parameterization (muP) con anchura base `d_base = 384`. En muP, la lectura final de logits se escala por `logit_mult = 384 / d_model`; para este checkpoint `d_model = 384`, por lo que el factor es 1, pero la model card insiste en cargar siempre mediante `load_novomolgen` para garantizar la coherencia del escalado si se reutiliza el mismo codigo con anchuras distintas.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El nombre del checkpoint (`smiles_gpe`) indica que el entrenamiento esta orientado a la generacion de cadenas SMILES, presumiblemente con algun mecanismo de guiado gramatical o de politica (GPE), pero la model card no especifica los detalles tecnicos de dicho mecanismo.

## Capacidades

- Generacion de texto en el dominio quimico, concretamente cadenas SMILES que representan moleculas.
- Generacion autoregresiva condicionada por prefijo o prompt (text-generation).
- Compatible con la libreria `transformers` y con `text-generation-inference` (tag `endpoints_compatible`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el modelo esta orientado a notacion SMILES, no a lenguaje natural.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES condicionadas por un prompt inicial para proponer compuestos que luego se filtran con RDKit por validez, propiedades ADME o similitud a un farmacoforo.
- Aumento de datos para modelos predictivos de propiedades: generar un conjunto amplio de SMILES validos para preentrenar o aumentar datasets de modelos de QSAR/propiedades fisicoquimicas.
- Filtrado y validacion de SMILES en pipelines de quimioinformatica: integrar el modelo como generador de referencia para comparar distribuciones quimicas o para completar fragmentos moleculares.
- Exploracion de espacio quimico en optimizacion multiobjetivo: usar el modelo como generador dentro de un bucle de optimizacion (por ejemplo, con scoring externo de docking o de propiedades) para proponer nuevas iteraciones de moleculas.
- Prototipado rapido en entornos con recursos limitados: con 32M de parametros y licencia Apache 2.0, es viable ejecutarlo en una GPU consumer o incluso en CPU para experimentos de investigacion y docencia.
- Generacion condicionada por fragmentos o scaffolds: dado un prefijo SMILES que representa un nucleo estructural, el modelo puede completar la molecula con sustituyentes, util en tecnicas de scaffold hopping.
- Servicio de generacion via TGI: al estar etiquetado como `endpoints_compatible` y `text-generation-inference`, puede desplegarse como endpoint HTTP para servir generacion de SMILES a otras aplicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 130 MB solo para pesos (32,26M x 4 bytes), mas overhead de activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU moderna.
- VRAM estimada en fp16/bf16: aproximadamente 65 MB para pesos, mas overhead; inferior a 1 GB en total para contextos cortos.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada; tambien es viable en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` con `load_novomolgen` (metodo recomendado por el autor), `text-generation-inference` (tag `endpoints_compatible`), y potencialmente `llama.cpp`/`Ollama` si se convierte a GGUF, aunque no se documenta soporte oficial.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de una comparativa publicada por el autor. Como referencia cualitativa de la categoria (modelos quimicos basados en lenguaje para generacion de SMILES), se podrian considerar alternativas como ChemGPT, MolT5 o modelos quimicos basados en GPT-2, pero no se dispone de informacion suficiente en la documentacion proporcionada para establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen qwen3 32M | 32,26M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas quimicas (ChemGPT, MolT5, etc.) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos: al ser un modelo de lenguaje sobre notacion quimica, no garantiza validez sintactica ni quimica de las cadenas generadas; es necesario validar con RDKit u otra herramienta.
- Escalado muP obligatorio: no debe muestrearse directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de lectura muP (`logit_mult = 384 / d_model`); en este checkpoint el factor es 1, pero ignorar esta advertencia puede producir temperaturas efectivas incorrectas en otros checkpoints de la familia.
- Sesgos del dataset de entrenamiento: no se documenta la composicion del dataset, por lo que puede haber sesgos hacia ciertos espacios quimicos (por ejemplo, farmacos pequenos) y poca cobertura de quimica organometalica o inorganica.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto; el modelo esta orientado a SMILES, no a lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero se recomienda revisar las condiciones del proyecto NovoMolGen y del codigo de carga (`src.utils.runtime`) para cumplir con las obligaciones de atribucion.
- Caveat de produccion: el modelo es un checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de validacion en produccion ni de evaluacion independiente.
- Dependencia de codigo externo: la carga recomendada requiere el modulo `src.utils.runtime` del proyecto NovoMolGen, que no forma parte del repo de Hugging Face; es necesario obtenerlo del repositorio del autor.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_smiles_gpe_e14c2dd7
- Repositorio del proyecto NovoMolGen: no disponible en la informacion proporcionada
- Paper: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
