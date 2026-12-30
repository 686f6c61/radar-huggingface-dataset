# hexera-org/GmshNet-8B-v0.1-GGUF

## Resumen

GmshNet-8B-v0.1-GGUF es la distribucion en formato GGUF de GmshNet-8B-v0.1, un modelo de razonamiento de 8.000 millones de parametros especializado en generar scripts de Python para la API de Gmsh 5, la libreria open source de mallado y preprocesado CAD para analisis por elementos finitos (FEA) y volumentes finitos (CFD). Lo desarrolla la organizacion hexera-org y parte de Ministral-3-8B-Reasoning-2512, sobre el que se aplico un ajuste fino supervisado con el conjunto GmshNet-SFT-193k.

El modelo resuelve un problema muy concreto del flujo de trabajo en simulacion numerica: traducir una descripcion en lenguaje natural de una geometria y unas necesidades de mallado (tamanos, refinamiento local, campos de tamano, capas limite, grupos fisicos) en un script ejecutable que escribe un fichero `mesh.msh` valido. Ademas, incorpora capacidad de autoreparacion: cuando Gmsh devuelve un error o un traceback, el modelo puede corregir el script a partir de ese mensaje.

Su relevancia actual radica en que cubre un nicho poco atendido por los modelos generalistas: la generacion de codigo de dominio cientifico con conocimiento especifico de API (OCC/OpenCascade, kernel integrado de Gmsh, formatos de malla, exportacion a solvers como OpenFOAM, FEniCS, SU2, Elmer, CalculiX o Code_Aster). La distribucion GGUF permite ejecutarlo en local con llama.cpp sin necesidad de GPU de datacenter. El modelo trabaja en ingles y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Ministral-3-8B-Reasoning-2512); detalles finos no disponibles |
| Parametros totales | 8B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor sugerido en el comando de ejemplo con `-c 32768`); maximo nativo no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_1, Q5_0, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_XS, IQ3_XXS, Q2_K, IQ2_M |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones generadas con llama.cpp b13435; el modelo base esta en bfloat16) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la familia Mistral/Ministral; la model card etiqueta el modelo como `mistral`, `ministral`, `ministral-3` y `8b`, lo que indica que es un transformer decoder-only de aproximadamente 8.000 millones de parametros con atencion causal estandar. No se documentan innovaciones arquitectonicas propias (no hay atencion lineal, SSM ni mezcla de expertos). El modelo base se distribuye en bfloat16 y las cuantizaciones GGUF se han generado con llama.cpp b13435, usando una importance matrix calculada sobre el propio conjunto de entrenamiento GmshNet-SFT-193k para las cuantizaciones por debajo de Q8_0.

El entrenamiento consistio en ajuste fino supervisado (SFT) con LoRA/PEFT sobre Ministral-3-8B-Reasoning-2512, usando el dataset GmshNet-SFT-193k (193.000 ejemplos, segun el nombre del conjunto). El modelo esta entrenado para emitir un bloque de razonamiento delimitado por etiquetas think, seguido de un plan breve y un unico script de Python que genera `mesh.msh`. La plantilla de chat embebida en los ficheros GGUF anade el system prompt de GmshNet. No se indican datos sobre RLHF, DPO ni numero total de tokens de entrenamiento.

## Capacidades

- Generacion de scripts completos de Python para la API de Gmsh 5, con geometria 2D y 3D, mallas tetraedricas y hexaedricas, triangulares y cuadrangulares.
- Razonamiento explicito mediante etiquetas think, con un bloque de cadena de pensamiento antes del plan y del codigo.
- Refinamiento local de malla, campos de tamano (size fields), capas limite (boundary layers) y grupos fisicos.
- Uso del kernel OCC/OpenCascade para geometria CAD y exportacion en formato `.msh`.
- Generacion de codigo para preparar mallas destinadas a solvers como OpenFOAM, FEniCS/DOLFINx, SU2, ElmerFEM, CalculiX o Code_Aster.
- Autocorreccion: puede reescribir el script a partir de mensajes de error y tracebacks devueltos por Gmsh.
- Modelado parametrico y scripting de geometria algorismica.
- Conversacion multi-turno (etiqueta `conversational`) y generacion de texto general en ingles.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Capacidades de vision o audio: no disponibles (modelo de texto).

## Casos de uso

- Generacion automatica de scripts de mallado en pipelines de simulacion: el modelo recibe la descripcion geometrica y las especificaciones de refinamiento, y devuelve un script ejecutable que produce `mesh.msh`. Encaja en un pipeline CI/CD que ejecute el script y valide la malla antes de lanzar el solver.
- Preprocesado CAD-to-mesh en entornos de ingenieria: integrado en una herramienta interna que convierte ficheros CAD en mallas listas para FEA o CFD, reduciendo el tiempo de preparacion manual del analisis.
- Reparacion automatica de scripts fallidos: en un bucle de ejecucion, si Gmsh lanza un traceback, se reinyecta el error en el modelo para que reescriba la linea o bloque problematico. Util en herramientas de scripting asistido para usuarios no expertos en la API.
- Refinamiento adaptativo de mallas para estudios de concentracion de tensiones: el modelo puede generar campos de tamano basados en distancia a bordes o agujeros, con transicion de elementos finos a gruesos, como en el ejemplo de la placa con agujero circular.
- Generacion de capas limite para CFD: creacion de capas prismaticas junto a paredes solidas en mallas de volumen, con espesor y ratio de crecimiento configurables, para su uso posterior en OpenFOAM o SU2.
- Prototipado docente e investigacion: investigadores que necesitan protestar rapidamente una geometria o un esquema de mallado en Python sin dominar la API de Gmsh 5, especialmente en estudios de mecanica de solidos, termica o electromagnetismo.
- Estandarizacion de scripts en equipos de simulacion: el modelo produce scripts con estructura homogenea (plan + script), lo que facilita revisiones y reutilizacion en un repositorio comun de utilidades de mallado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (tamano de los ficheros GGUF, sin contar overhead del contexto y de la KV cache):
  - F16: 16,99 GB.
  - Q8_0: 9,03 GB (recomendada por el autor como la mas fiel al modelo original).
  - Q6_K: 6,97 GB (recomendada si hay menos memoria).
  - Q5_K_M: 6,06 GB; Q5_0: 5,93 GB; Q5_1: 6,41 GB; Q5_K_S: 5,92 GB.
  - Q4_K_M: 5,20 GB; Q4_K_S: 4,95 GB; Q4_0: 4,94 GB; Q4_1: 5,42 GB; IQ4_NL: 4,94 GB; IQ4_XS: 4,70 GB.
  - Q3_K_M: 4,24 GB; Q3_K_L: 4,57 GB; Q3_K_S: 3,87 GB; IQ3_M: 3,99 GB; IQ3_XS: 3,71 GB; IQ3_XXS: 3,46 GB.
  - Q2_K: 3,35 GB; IQ2_M: 3,11 GB.
- Cabe en GPU de consumo: Q4_K_M (5,2 GB) y Q3_K_M (4,24 GB) caben con holgura en una RTX 4060 Ti 8 GB o RTX 3060 12 GB. Q5_K_M y Q6_K caben en GPUs de 8 GB con contextos cortos; para contexto de 32.768 tokens con KV cache en f16 hace falta mas memoria y se recomienda Q4_K_M o inferior, o bien CPU con RAM suficiente.
- GPUs recomendadas: para uso local sin compromiso de calidad, RTX 4090, RTX A5000 o L40 con Q8_0; para despliegue en servidor con batching, A100 40/80 GB o H100 80 GB con la cuantizacion F16 o Q8_0. En CPU se puede ejecutar con Q8_0 (9 GB) o Q4_K_M (5,2 GB), aunque el throughput cae.
- Opciones de despliegue: llama.cpp/llama-server (recomendado y documentado; `llama-server -m GmshNet-8B-v0.1-Q8_0.gguf --jinja -c 32768`), Ollama (importando el GGUF), TGI y vLLM (con el modelo base o los GGUF, aunque el ejemplo del autor usa el servidor de llama.cpp). El formato GGUF es directamente compatible con llama.cpp, Ollama y cualquier cliente cuyo backend sea llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La cuantizacion Q8_0 produce 9,03 GB de pesos y el contexto de trabajo tipico es largo (el ejemplo pide `max_tokens` 12.000), lo cual condiciona el coste por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GmshNet-8B-v0.1-GGUF | 8B (no verificado) | 32.768 (recomendado) | Gmsh 5 / Python; mallado FEA-CFD | Apache 2.0 | Hugging Face, 7.056 descargas |
| Ministral-3-8B-Reasoning-2512 | 8B | No disponible en esta ficha | Razonamiento generalista | Licencia Mistral (consultar) | Hugging Face |
| Llama 3.1 8B Instruct | 8B | 128.000 | Generacion generalista | Llama Community License | Hugging Face |
| Qwen2.5-Coder 7B Instruct | 7B | 32.768 | Codigo generalista | Apache 2.0 | Hugging Face |

Las alternativas de la tabla comparan modelos de tamano proximo, pero ninguno esta especializado en la API de Gmsh 5 ni en mallado cientifico. El valor diferencial de GmshNet-8B es el dominio: no solo genera codigo Python general, sino codigo especifico de Gmsh con conceptos como campos de tamano, grupos fisicos, capas limite o el kernel OCC. No se dispone de benchmarks que permitan cuantificar el salto frente a los modelos generalistas en tareas de este dominio.

## Limitaciones y advertencias

- Idiomas: entrenado unicamente en ingles (`language: en`). No hay evidencia de rendimiento en castellano ni en otros idiomas; las peticiones en castellano probablemente degraden la calidad del codigo generado.
- Riesgo de alucinacion de API: aunque el modelo esta ajustado especificamente a la API de Gmsh 5, un LLM puede inventar nombres de funciones, argumentos o combinaciones invalidas. Conviene ejecutar siempre el script generado y validar la malla resultante.
- Las cuantizaciones bajas (Q2_K, IQ2_M, Q3_*) pueden degradar la precision en llamadas de API concretas; el propio autor recomienda Q8_0 o Q6_K y advierte que ficheros mayores cometen menos errores.
- No hay resultados de benchmarks publicados, por lo que el rendimiento cuantitativo frente a alternativas generalistas no esta verificado de forma independiente.
- El modelo base es Ministral-3-8B-Reasoning-2512, con su propia licencia de Mistral; esta ficha adopta Apache 2.0 segun la model card del autor, pero conviene revisar la licencia del modelo base antes de uso comercial si el producto final se basa en el modelo original en vez de en la cuantizacion GGUF.
- Sesgos del modelo base heredados (Ministral-3-8B): no documentados en esta distribucion.
- Aplicabilidad limitada: no cubre generacion de mallas mediante herramientas distintas de Gmsh (por ejemplo, Cubit, ANSA o Pointwise). El tag indica Gmsh 5 y `python-gmsh`.
- El contexto recomendado de 32.768 tokens debe soportar la respuesta completa, que incluye razonamiento y script; el ejemplo pide `max_tokens` 12.000, lo que supone un coste significativo por peticion si se ejecuta en produccion.
- Sobre el recuento de parametros: el nombre del modelo es 8B, pero el recuento no esta verificado, y el tamano del repo (223,6 GB) incluye los 21 ficheros GGUF, no los pesos reales de un unico fichero.

## Enlaces

- Modelo GGUF: https://huggingface.co/hexera-org/GmshNet-8B-v0.1-GGUF
- Modelo base original (bfloat16): https://huggingface.co/hexera-org/GmshNet-8B-v0.1
- Dataset de ajuste fino: https://huggingface.co/datasets/hexera-org/GmshNet-SFT-193k
- Modelo base Ministral-3-8B-Reasoning-2512: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- DOI del modelo: doi:10.57967/hf/9190
