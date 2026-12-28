# marinarosa/pasqualina-b2-4b

## Resumen

Pasqualina B2 4B es un modelo de correccion gramatical en ingles desarrollado por el usuario marinarosa sobre la base de Qwen3-4B-Instruct-2507. Su tarea principal es la edicion minima de texto en ingles no nativo, con enfasis en calcos del portugues brasileno al ingles americano, devolviendo el texto natural correcto sin cambios cuando no requiere modificaciones. Se distribuye con pesos BF16 fusionados tras dos etapas de entrenamiento (SFT y LoRA con DPO), sin necesidad de adaptador externo.

El modelo es relevante en el ambito de investigacion en correccion de errores gramaticales (GEC) por su enfoque de edicion minima con datos de preferencia on-policy, que reduce las modificaciones innecesarias sobre texto limpio frente a alternativas supervisadas o con preferencias offline. El repositorio tiene 164 descargas, licencia research-only y un tamano de 8,1 GB.

Con 4B parametros de arquitectura Qwen3 y pesos BF16, el modelo se orienta a evaluacion academica y prototipos de edicion asistida, no a produccion sin revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer decoder-only, segun base_model) |
| Parametros totales | 4B (derivados del nombre y del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 publicado; cuantizaciones GGUF disponibles en la version posterior pasqualina-1.2-GGUF, no disponibles para este modelo |
| Idiomas soportados | en (ingles, con foco en ingles americano y calcos del portugues brasileno) |
| Licencia | research-only (other) |
| Formato de pesos | safetensors (BF16, fusionados) |

## Arquitectura y entrenamiento

Pasqualina B2 4B parte de Qwen3-4B-Instruct-2507 con arquitectura Qwen3 de tipo transformer decoder-only. El entrenamiento se realizo en dos fases: en la Fase A se aplico SFT sobre 32.000 pares de entrada-salida, de los cuales una cuarta parte solicitaba copiar literalmente ingles aceptable; en la Fase B2 se aplico un adaptador LoRA sobre el modelo de la Fase A y una optimizacion DPO que prefiere la correccion minima util frente a reescrituras extensas, con una perdida SFT adicional que protege la respuesta preferida.

La innovacion destacable es el uso de datos de preferencia on-policy generados a partir de los errores del propio modelo (ediciones no deseadas y excesivas producidas por la Fase A), lo que segun la model card funciono mejor que la Fase B1, basada en reescrituras verbosas sinteticas como ejemplos negativos. Los pesos publicados incluyen ambas fases fusionadas en un unico modelo BF16 sin adaptador separado.

## Capacidades

- Correccion gramatical y de uso del ingles no nativo con edicion minima.
- Deteccion y correccion de calcos del portugues brasileno al ingles americano.
- Preservacion literal de ingles nativo correcto (copia exacta cuando no hay cambios necesarios).
- Generacion de texto conversacional mediante plantilla de chat de Qwen3.
- Soporte de system prompt para especificar la tarea de edicion.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento extendido declarados.

## Casos de uso

- Edicion asistida de textos academicos de autores lusofonos en ingles: el modelo aplica correcciones minimas sobre articulos y tesis, manteniendo intactas las construcciones correctas.
- Revision de documentacion tecnica en ingles no nativo: permite corregir preposiciones y frases no naturales en READMEs y guias sin reescribir el contenido.
- Prototipos de investigacion en GEC: sirve como linea base editable y reproducible sobre CoNLL-2014 y el conjunto interno de calcos portugueses.
- Pretratamiento de corpus para anonimizacion y normalizacion linguistica: corrige ingles no estandar antes de tareas posteriores de NLP, siempre con revision humana.
- Asistencia a estudiantes de ingles: genera sugerencias de correccion puntual que un tutor puede revisar antes de aplicarlas.
- Evaluacion comparativa de metodos de preferencia: la diferencia entre Fases A, B1 y B2 permite estudiar el efecto de datos on-policy frente a offline en tareas de edicion.

## Benchmarks y rendimiento

| Modelo | CoNLL-14 F0.5 | Calco portugues F0.5 | Texto limpio modificado | Latencia mediana por peticion |
|---|---:|---:|---:|---:|
| Qwen3-4B sin ajuste | 26,70 | 37,34 | 65,00% | 834 ms |
| Qwen3-14B-FP8 sin ajuste | 43,54 | 53,69 | 50,75% | 1.544 ms |
| Fase A: SFT | 55,49 | 89,20 | 6,58% | 870 ms |
| Fase B1: preferencias offline | 55,24 | 88,93 | 8,08% | 869 ms |
| Fase B2: preferencias on-policy | 57,83 | 91,78 | 3,58% | 870 ms |

CoNLL-2014 contiene 1.312 frases de 50 ensayos de estudiantes con dos anotadores; el conjunto de calcos portugueses tiene 190 ejemplos en 18 categorias y fue creado para el proyecto. En la prueba de texto limpio, 43 cambios sobre 1.200 frases decian que 31 corregian errores reales y 12 eran no deseados, con tasa estimada de edicion no deseada de aproximadamente 1%; el modelo copio exactamente 400 frases de WikiText, pero modifico el 14,11% de frases de ensayos nativos sin correccion de referencia. Las mediciones se realizaron en una GPU NVIDIA L4, con throughput en lotes de 4.520 tokens por segundo y coste estimado de procesamiento de 0,0483 USD por millon de tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB de pesos, con al menos 16 GB de VRAM recomendados por el autor.
- GPU recomendadas: NVIDIA L4 (usada en las mediciones), A100, H100 para mayor throughput; RTX 4090 y GPUs consumer con 16 GB o mas pueden ejecutar el modelo en BF16.
- Cabe en GPU consumer con al menos 16 GB de memoria; no hay cuantizaciones oficiales publicadas para este modelo, aunque la version posterior pasqualina-1.2-GGUF las ofrece fuera de este repositorio.
- Opciones de despliegue: transformers con PyTorch, text-generation-inference y endpoints compatibles segun las etiquetas del repositorio.
- Latencia y throughput: 870 ms de mediana por peticion individual y 4.520 tokens por segundo en lotes en L4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CoNLL-14 F0.5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pasqualina B2 4B | 4B | no disponible | 57,83 | research-only | Hugging Face |
| Qwen3-4B-Instruct-2507 sin ajuste | 4B | no disponible | 26,70 | no disponible en la informacion | publicado |
| Qwen3-14B-FP8 sin ajuste | 14B | no disponible | 43,54 | no disponible en la informacion | publicado |

No se dispone de comparativas con modelos dedicados a GEC en la informacion proporcionada.

## Limitaciones y advertencias

- No debe usarse sin revision humana en textos legales, medicos, financieros, de cumplimiento o de alto impacto.
- No es adecuado para ficcion, poesia, chistes ni redaccion deliberadamente inusual sin revision.
- No reconstruye de forma fiable frases largas o muy deterioradas.
- Es necesario enmascarar codigo, URLs, comandos e identificadores que deban permanecer exactos.
- El modelo se orienta al ingles americano; el ingles britanico valido no se trata como error pero no es el objetivo.
- Modifico el 14,11% de frases de ensayos nativos sin correccion de referencia, por lo que no esta listo para edicion automatica sin supervision.
- Licencia research-only: restricciones para uso comercial segun LICENSE.
- Los datos de preferencia provienen de los propios errores del modelo, con posible sesgo hacia sus patrones de fallo.
- El conjunto de calcos portugueses es interno y no es un benchmark publico independiente.

## Enlaces

- Hugging Face: https://huggingface.co/marinarosa/pasqualina-b2-4b
- Licencia: https://huggingface.co/marinarosa/pasqualina-b2-4b/blob/main/LICENSE
- Version posterior: https://huggingface.co/marinarosa/pasqualina-1.2
- Version posterior GGUF: https://huggingface.co/marinarosa/pasqualina-1.2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
