# Experimentlab/Vigyan-AI-32B

## Resumen

Vigyan-AI-32B es un modelo de lenguaje denso de 32.234.279.936 parametros desarrollado por ExperimentLab y publicado en Hugging Face bajo el identificador `Experimentlab/Vigyan-AI-32B`. Se presenta como un modelo fundacional "soberano" orientado a despliegue en centros de datos empresariales, con enfasis declarado en razonamiento cientifico multi-paso, matematicas simbolicas y verificacion deductiva formal. La model card lo vincula a la arquitectura OLMo 2 (tag `olmo2`) y a la linea de datos Dolma 3, aunque no se detallan los datos concretos de entrenamiento.

El modelo se distribuye con pesos en formato safetensors (64,5 GB en el repositorio) y una licencia propietaria denominada `experimentlab-commercial-eula`, que permite evaluacion academica y personal pero exige un acuerdo comercial para cualquier uso en produccion o integracion empresarial. Esta restriccion de licencia es el factor mas determinante para su adopcion: no es un modelo de codigo abierto en sentido estricto, sino un modelo de pesos disponibles con licencia comercial restrictiva.

Su relevancia actual radica en la propuesta de "emparejamiento de verificacion determinista" con un pipeline externo de CAS (SymEngine) y SMT (Z3) para reducir alucinaciones matematicas, asi como en su orientacion al cumplimiento del Reglamento Europeo de IA (articulos 11/12 y anexo IV). No obstante, la informacion publica disponible es escasa: no hay benchmarks, no se especifica la longitud de contexto y no se detallan los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (linaje OLMo 2, segun tag `olmo2`) |
| Parametros totales | 32.234.279.936 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el autor menciona soporte de GGUF y QLoRA en su oferta de servicios |
| Idiomas soportados | no disponible (la model card menciona evaluacion de seguridad en Hinglish/multilingue, sin lista formal) |
| Licencia | experimentlab-commercial-eula (propietaria; evaluacion academica y personal permitida, uso comercial requiere licencia) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 64,5 GB |
| Fecha de creacion | 2026-10-26 |
| Ultima actualizacion | 2026-12-11 |
| Descargas | 40 |
| Likes | 0 |

## Arquitectura y entrenamiento

La model card describe Vigyan-AI-32B como un transformer denso de 32B entrenado sobre corpus verificados de STEM, codigo y matematicas formales. El tag `olmo2` sugiere que los pesos derivan de la familia OLMo 2 de AI2, y la model card menciona explicitamente la "linea Dolma 3" como base de procedencia no copyleft, lo que el autor presenta como garantia de auditabilidad bajo el Reglamento Europeo de IA. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO; la unica referencia a post-entrenamiento aparece en la seccion de servicios, donde se citan tecnicas de QLoRA, DPO y CPT como parte de la oferta de adaptacion de dominio de ExperimentLab.

La innovacion tecnica declarada no reside en la arquitectura interna sino en el emparejamiento con un pipeline externo de verificacion: el "Vigyan Workstation Pro" combina un sistema de algebra computacional (SymEngine) y un solver SMT (Z3) para validar las salidas matematicas. Se trata, por tanto, de una propuesta de verificacion post-generacion y no de un mecanismo integrado en el modelo. No se documentan innovaciones como decodificacion especulativa, atencion lineal o arquitecturas hibridas.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a dominios cientificos y tecnicos.
- Razonamiento matematico y simbolico, con soporte declarado para verificacion mediante CAS (SymEngine) y SMT (Z3) a traves de un pipeline externo.
- Generacion de codigo, segun la composicion declarada del corpus de entrenamiento (STEM y codigo).
- Deduccion cientifica y verificacion formal deductiva como casos de uso principales.
- Despliegue on-premise sin egreso de datos a la nube ("zero cloud data egress").
- Capacidades multilingues: no disponible (solo se menciona Hinglish en el contexto de evaluacion de seguridad, sin lista de idiomas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita mas alla del razonamiento multi-paso.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Verificacion matematica asistida: el modelo genera derivaciones y el pipeline SymEngine/Z3 valida cada paso, lo que permite usar el sistema en entornos donde un error de calculo es inaceptable, como auditoria financiera o ingenieria.
- Investigacion cientifica interna: universidades y centros de I+D pueden desplegarlo on-premise para asistir en revision de literatura tecnica y generacion de hipotesis, amparados por la clausula de evaluacion academica de la licencia.
- Despliegue soberano en sector publico: la ausencia de egreso de datos y la orientacion al cumplimiento del Reglamento Europeo de IA lo hacen candidato para administraciones que exigen que los datos no salgan de su infraestructura.
- Generacion de codigo en entornos aislados: equipos con requisitos de confidencialidad pueden ejecutarlo en nodos GPU propios para asistencia de programacion sin enviar codigo a APIs externas.
- Formacion y docencia en STEM: la licencia permite uso en cursos universitarios, de modo que se puede emplear como tutor de matematicas y fisica en laboratorios docentes.
- Base para adaptacion de dominio: el autor ofrece fine-tuning con QLoRA, DPO y CPT sobre los pesos, lo que permite a una empresa construir un modelo especializado (por ejemplo, en normativa tecnica) manteniendo la propiedad del despliegue.
- Evaluacion de cumplimiento y auditoria de IA: el modelo puede integrarse en procesos de auditoria que requieran trazabilidad de pesos y procedencia documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors de 64,5 GB, en BF16 se requieren aproximadamente 64-70 GB de VRAM solo para los pesos, mas memoria para el contexto KV. En cuantizacion de 8 bits, en torno a 34-36 GB; en 4 bits, en torno a 18-20 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: la model card menciona explicitamente configuraciones de doble Nvidia A100 o H100, o nodos de 4x RTX 4090 / A6000.
- Cabe en GPU de consumo: si, en configuraciones multi-GPU (4x RTX 4090 segun el autor); una sola RTX 4090 de 24 GB no es suficiente en BF16.
- Opciones de despliegue: el autor cita soporte de GGUF y QLoRA en su oferta de servicios; no se confirman integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vigyan-AI-32B | 32,2B denso | no disponible | EULA comercial propietaria | Pesos en HF, uso comercial con licencia |
| OLMo 2 32B (AI2) | 32B denso | 4.096 tokens (ampliable) | Apache 2.0 | Abierto en HF |
| Qwen2.5-32B | 32,5B denso | 131.072 tokens | Apache 2.0 (mayoria de variantes) | Abierto en HF |
| Gemma 2 27B | 27B denso | 8.192 tokens | Gemma Terms of Use | Pesos en HF con licencia propia |

La comparativa se limita a parametros y licencia porque no hay benchmarks publicados de Vigyan-AI-32B. Frente a OLMo 2 32B, del que probablemente deriva, la diferencia principal es la licencia: OLMo 2 es Apache 2.0 mientras que Vigyan-AI-32B exige acuerdo comercial. Frente a Qwen2.5-32B, la ventaja declarada de Vigyan-AI es el pipeline de verificacion matematica, no el rendimiento bruto del modelo.

## Limitaciones y advertencias

- Licencia restrictiva: el uso comercial, la reventa cerrada y la integracion empresarial requieren un acuerdo con ExperimentLab; la licencia `other` con EULA propia impide tratarlo como codigo abierto.
- Ausencia total de benchmarks publicados: no hay evidencia verificable de rendimiento en MMLU, HumanEval, GSM8K ni otras pruebas estandar.
- Falta de transparencia en el entrenamiento: no se documentan tokens, composicion del dataset, fases de alineacion ni proceso de filtrado.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin confirmacion del autor.
- Idiomas no especificados: la unica referencia es Hinglish en el contexto de evaluacion de seguridad, lo que sugiere un foco en ingles e hindi sin confirmar.
- Riesgo de alucinacion: la reduccion de errores matematicos depende de un pipeline externo propietario (Vigyan Workstation Pro), no del modelo por si solo; sin ese pipeline, el riesgo de alucinacion persiste.
- Cifras de adopcion muy bajas (40 descargas, 0 likes) y fecha de publicacion futura respecto a los estandares habituales, lo que dificulta la validacion independiente.
- La model card mezcla informacion del modelo con material comercial y de servicios de consultoria, lo que reduce la claridad tecnica de la documentacion.
- No se confirma compatibilidad con frameworks de inferencia estandar (vLLM, TGI, llama.cpp) mas alla de la mencion generica a GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Experimentlab/Vigyan-AI-32B
- Portal de ExperimentLab: https://experimentlab.in
- Licencia comercial: https://experimentlab.in/licensing
- CLI tarkbench (GitHub): https://github.com/shreyansh001boy-tech/tarkbench
- Perfil GitHub: https://github.com/shreyansh001boy-tech
- Dataset de evaluacion tarkbench-starter-eval: https://huggingface.co/datasets/Experimentlab/tarkbench-starter-eval
- Perfil HF del autor secundario: https://huggingface.co/shreyansh12183
- Contacto de licencias: support@experimentlab.in
- Contacto directo del fundador: shreyansh@experimentlab.in
