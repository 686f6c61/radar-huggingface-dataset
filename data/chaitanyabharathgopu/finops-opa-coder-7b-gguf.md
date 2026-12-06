# CHAITANYABHARATHGOPU/finops-opa-coder-7b-gguf

## Resumen

finops-opa-coder-7b-gguf es un modelo de generacion de texto de 7 mil millones de parametros, publicado por Chaitanya Bharath Gopu (omnigcloud) bajo licencia Apache-2.0, especializado en deteccion de desviaciones (drift) de costes multi-nube y en la generacion de politicas de remediacion en Rego para Open Policy Agent (OPA). Se distribuye unicamente en formato GGUF cuantizado a 4 bits, pensado para ejecucion local con Ollama o llama.cpp, lo que reduce la barrera de despliegue en entornos de ingenieria de plataforma.

El modelo parte de la familia Qwen2 (tag `qwen2` en el repositorio) y se ha sometido a un proceso de cuantizacion post-entrenamiento sobre hardware OCI Ampere A1 y Apple Silicon, con una huella declarada de 0,42 kg de CO2 equivalente. Su proposito es cubrir un nicho concreto: dado un estado de infraestructura como codigo (Terraform) y una desviacion de coste detectada, producir la politica Rego que corrija o bloquee el cambio.

Es relevante para equipos de plataforma y FinOps que quieren incorporar guardarrailes de coste en sus pipelines sin depender de un servicio en la nube. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y los datos de evaluacion son declarados por el autor sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tag del repositorio) |
| Parametros totales | 7 mil millones (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (GGUF); no se detallan variantes adicionales |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (unico formato publicado) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo deriva de la familia Qwen2, un transformer decoder-only con atencion causal estandar. El repositorio solo publica los pesos cuantizados a 4 bits en GGUF; no se documenta el proceso de ajuste fino previo a la cuantizacion, ni el volumen de tokens de entrenamiento, ni la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion declarada es de dominio, no arquitectonica: el ajuste orientado a FinOps y OPA Rego, junto con un conjunto de evaluacion propio (`omnigcloud/cloud-finops-opa-drift-eval`) que mide la coincidencia exacta de la politica generada frente a la politica de referencia. La cuantizacion se realizo en infraestructura local (OCI Ampere A1 y Apple Silicon), lo que sugiere un pipeline de conversion ligero y reproducible, aunque no se detallan los parametros de calibracion ni las herramientas empleadas.

## Capacidades

- Generacion de texto tecnico orientado a infraestructura como codigo y politicas de cumplimiento.
- Generacion de politicas Rego para Open Policy Agent a partir de descripciones de desviaciones de coste.
- Razonamiento sobre configuraciones Terraform y deteccion de cambios que impactan en el coste.
- Deteccion de drift de costes en entornos multi-nube (segun la descripcion del autor).
- Generacion de remediaciones expresadas como politica ejecutable.
- Ejecucion local mediante Ollama y llama.cpp gracias al formato GGUF de 4 bits.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Guardarrailes de coste en pipelines de Terraform: el modelo recibe el diff del plan y la desviacion de coste estimada, y devuelve una politica Rego que bloquea o condiciona el cambio antes del apply, integrándose como paso de validacion en CI/CD.
- Revision de pull requests de infraestructura: un bot puede invocar el modelo sobre el diff de Terraform para generar la politica de admision correspondiente y adjuntarla como comentario al PR, reduciendo la revision manual de reglas de coste.
- Remediacion automatizada de drift: ante una alerta de desviacion de coste multi-nube, el modelo propone la politica Rego concreta que restaura la configuracion esperada, que un operador revisa y aplica.
- Migracion de reglas de coste entre nubes: dado un conjunto de politicas de un proveedor, el modelo ayuda a redactar el equivalente para otro proveedor manteniendo la logica de limites y etiquetas.
- Formacion y documentacion interna: generar ejemplos de politicas Rego comentadas a partir de casos reales de la organizacion, utiles para incorporar nuevos ingenieros de plataforma.
- Despliegue en entornos air-gapped: al ser un GGUF de 4 bits ejecutable con Ollama, puede correr en estaciones de trabajo o servidores sin salida a Internet, requisito habitual en banca y sector publico.
- Prototipado rapido de politicas: usar el modelo como primer borrador de una regla OPA que luego se valida con `opa test`, acelerando la iteracion sobre reglas de coste complejas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| cloud-finops-opa-drift-eval | Exact Policy Match (exact_match) | 0,914 |

No se han publicado en la informacion disponible resultados en benchmarks generales como MMLU, HumanEval o GSM8K, ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 4-5 GB para el archivo GGUF de 4 bits de un modelo de 7B, mas overhead de contexto KV; el dato exacto no esta disponible.
- GPU recomendadas: no disponibles en la documentacion; por tamano, cualquier GPU con 8 GB o mas de VRAM deberia ser suficiente para el archivo cuantizado.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070 y superiores); no confirmado por el autor.
- Opciones de despliegue: Ollama (`ollama run hf.co/omnigcloud/finops-opa-coder-7b-gguf`) y llama.cpp, segun los tags del repositorio. vLLM y TGI no se mencionan y requeririan conversion a otro formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables especializados en FinOps y OPA Rego en la documentacion proporcionada. Como referencia de categoria (modelos de codigo de 7B en GGUF), podrian considerarse Qwen2.5-Coder-7B o CodeLlama-7B, pero no se han aportado datos de rendimiento de este modelo frente a ellos, por lo que la comparacion cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Especializacion FinOps/OPA |
|---|---|---|---|---|---|
| finops-opa-coder-7b-gguf | ~7B | no disponible | Apache-2.0 | GGUF 4-bit | Si (declarada) |
| Qwen2.5-Coder-7B | 7B | no disponible en esta ficha | Apache-2.0 | safetensors, GGUF | No |
| CodeLlama-7B | 7B | no disponible en esta ficha | Llama 2 custom | safetensors, GGUF | No |

## Limitaciones y advertencias

- Los resultados de benchmark (0,914 de Exact Policy Match) son declarados por el autor y no estan verificados de forma independiente.
- El repositorio presenta cero descargas y cero likes, lo que indica ausencia de validacion por parte de la comunidad.
- No se documentan sesgos conocidos, composicion del dataset de ajuste ni procesos de alineacion; el riesgo de alucinacion en la generacion de politicas Rego es real y requiere validacion con `opa test` antes de produccion.
- Solo se publica formato GGUF de 4 bits; no hay pesos en safetensors ni versiones de mayor precision, lo que limita el ajuste fino posterior y la evaluacion de la perdida por cuantizacion.
- No se especifican idiomas soportados ni longitud de contexto, datos criticos para planificar su integracion.
- La licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye "tal cual", sin garantias; el autor no ofrece SLA ni soporte.
- El nombre del modelo en la model card (`omnigcloud/finops-opa-coder-7b-gguf`) difiere del ID del repositorio en Hugging Face (`CHAITANYABHARATHGOPU/finops-opa-coder-7b-gguf`), lo que puede provocar errores al referenciarlo.
- No hay informacion sobre tool calling ni soporte de agentes, por lo que no debe asumirse su integracion en frameworks de agentes sin pruebas previas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CHAITANYABHARATHGOPU/finops-opa-coder-7b-gguf
- Sitio del autor: https://omnigcloud.com
- Dataset de evaluacion (referenciado): omnigcloud/cloud-finops-opa-drift-eval (tipo declarado en el model-index; no se ha proporcionado URL directa)
