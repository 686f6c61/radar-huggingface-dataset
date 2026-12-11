# esraderey/chispa-arges-40m-python

## Resumen

CHISPA-Arges-40M-python es un modelo de completado de código Python de tamano diminuto (39,7 millones de parametros) desarrollado por esraderey como segundo miembro de la serie CHISPA. Se trata de un artefacto de investigacion entrenado desde cero, cuyo objetivo no es actuar como asistente conversacional de código, sino resolver la tarea de fill-in-the-middle (FIM): completar el hueco existente entre un prefijo y un sufijo de código. Adopta la arquitectura Qwen3 (`Qwen3ForCausalLM`) con 20 capas, dimension oculta de 384 y una ventana de contexto de 4.096 tokens.

El modelo resulta relevante por su enfoque en contexto de repositorio (Repo-Packs): encadena modulos de un mismo repositorio en orden topologico de imports, incluyendo dependencias completas o resumidas a firmas mediante el token `<|sym_stub|>`, lo que permite al modelo razonar sobre simbolos definidos en otros ficheros. Se entreno sobre 6.000 millones de tokens de `codeparrot/codeparrot-clean` filtrado por licencia permisiva, con un tokenizador BPE propio de 16.384 piezas (Arges-BPE-16k) que incluye tokens de control especificos para FIM y contexto de repositorio.

Con solo 0,1 GB de pesos en safetensors y licencia MIT, es un candidato practico para experimentacion en entornos con recursos limitados, integracion en editores o pipelines de CI, y estudio de tecnicas de entrenamiento a escala reducida (Muon, MTP, FlexAttention). Su utilidad debe entenderse acotada a completado de codigo, no a generacion a partir de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (`Qwen3ForCausalLM`), transformer decoder-only con GQA y QK-Norm |
| Parametros totales | 39.733.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el tokenizador es compatible con llama.cpp) |
| Idiomas soportados | codigo (Python); el campo `language` de la model card es `code` |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 con dimension oculta d=384, 20 capas, atencion GQA de 8 cabezas de consulta y 2 de clave/valor (head dim 64) con QK-Norm, FFN SwiGLU de 1.024, RMSNorm, RoPE con theta=100.000, embeddings atados y contexto de 4.096 tokens. La cache KV ocupa 10.240 bytes por token en bf16. El tokenizador Arges-BPE-16k es un BPE a nivel de byte de 16.384 piezas con pretokenizacion de Qwen2 (compatible con llama.cpp), piezas de sangria de 2 a 24 espacios y 8 tokens de control: `<|endoftext|>`, `<|fim_prefix|>`, `<|fim_middle|>`, `<|fim_suffix|>`, `<|fim_pad|>`, `<|repo_name|>`, `<|file_sep|>` y `<|sym_stub|>`. Segun el autor, usa un 4,6 % menos de tokens que el tokenizador de CHISPA-20M sobre el mismo codigo.

El entrenamiento consumio 6.000 millones de tokens en 22.889 pasos de 262.144 tokens sobre una H100 SXM durante 4,4 horas. Se uso Muon para las matrices y AdamW para los embeddings, con calendario WSD (calentamiento de 0,15B, tramo estable de 4,65B con ventana de 2.048 y mezcla 75/25 de archivos sueltos y Repo-Packs, y decaimiento de 1,2B con ventana de 4.096 y mezcla 60/40). La atencion se enmascaro por documento con FlexAttention reiniciando posiciones. Se anadio una cabeza auxiliar MTP (t+2) con peso 0,15 que decae a 0, y en el decaimiento la perdida pondera x1,35 los identificadores y x0,25 los comentarios y docstrings. La perdida final de entropia cruzada sin ponderar fue de 1,207 nats por token. La cabeza MTP no se incluye en los pesos publicados; la conversion desde el formato de laboratorio presenta una diferencia maxima de logits de 7,6e-05 en fp32 y 5,8e-05 al recargar en bf16.

## Capacidades

- Completado de codigo Python mediante fill-in-the-middle en modos PSM y SPM, con el hueco entre prefijo y sufijo.
- Completado a nivel de repositorio: encadena modulos por orden topologico de imports e incluye firmas de dependencias mediante `<|sym_stub|>`.
- Completado de linea y de bloque alineado a nodos del AST (llamadas, asignaciones, retornos y bloques).
- Generacion de identificadores coherentes con el contexto (la perdida pondera los identificadores durante el decaimiento).
- Manejo de sangria mediante piezas dedicadas del tokenizador (2 a 24 espacios).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta instrucciones en lenguaje natural: no es un asistente conversacional.
- Capacidades multilingues limitadas al codigo Python; el campo de idioma es `code`.
- No dispone de vision, audio ni modo de razonamiento (thinking).

## Casos de uso

- Autocompletado en editores de codigo: el modelo completa el hueco entre el codigo ya escrito y el sufijo posterior, adecuado para integraciones tipo plugin que envian prefijo/sufijo al servidor y reciben el fragmento generado.
- Completado consciente del repositorio en pipelines de CI: anteponiendo `<|repo_name|>`, los `<|file_sep|>` y las firmas de modulos importados, el modelo puede proponer lineas que referencian simbolos definidos en otros ficheros (la evaluacion reporta un 4,3 % de nombres fuera de ambito entre los que compilan).
- Generacion de tests unitarios incompletos: dado un esqueleto de test con el cuerpo vacio, el modelo rellena la asercion o la llamada esperada a partir del contexto del modulo bajo prueba.
- Relleno de cuerpos de funciones a partir de la firma y el docstring: util para prototipado rapido donde el desarrollador ya ha escrito la signatura y el modelo propone la implementacion.
- Educacion y ensenanza de Python: al ser un artefacto de investigacion pequeno y con licencia MIT, sirve para demostrar tecnicas de FIM, contexto de repositorio y filtrado de datos en cursos o talleres.
- Investigacion sobre entrenamiento a escala reducida: reproducible en una sola H100 en 4,4 horas, sirve como base para experimentar con Muon, MTP, FlexAttention y mezclas de datos.
- Despliegue en entornos con recursos muy limitados: con 0,1 GB de pesos, puede ejecutarse en CPU o GPU de gama baja para tareas de autocompletado offline.

## Benchmarks y rendimiento

Evaluacion sobre los 6.958 repositorios retenidos (particion Arges-Eval). El autor advierte que la comparacion con CHISPA-20M no es controlada: este ultimo tiene la mitad de parametros, ventana de 1.024 tokens y se entreno con 521M tokens.

| Metrica | Arges-40M | CHISPA-20M |
|---|---|---|
| Bits por byte (2.000 archivos, 22,9 MB) | 0,443 | 0,590 |
| Cursores: completado exacto (20.000 cursores) | 7,9 % | 0,3 % |
| Cursores: primera linea exacta | 9,0 % | 1,9 % |
| Cursores: el archivo compila con lo generado | 97,6 % | 23,7 % |
| Cursores: nombres fuera de ambito (entre los que compilan) | 4,3 % | 10,8 % |
| Repo-FIM sin contexto: resto de linea exacto (5.000 llamadas) | 16,1 % | 1,1 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,2 GB en bf16 (39,7M parametros); en cuantizacion de 8 bits o 4 bits, por debajo de 0,1 GB.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060, RTX 4090, A100 y H100; el modelo es tan pequeno que el cuello de botella sera el lanzamiento de kernels, no la memoria.
- Cabe en cualquier GPU consumer, e incluso en CPU con latencia aceptable para autocompletado interactivo.
- Opciones de despliegue: transformers (probado con la version 5.2), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; el tokenizador es compatible con llama.cpp, lo que abre la puerta a Ollama y a herramientas basadas en GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La cache KV de 10.240 bytes por token en bf16 permite ventanas de 4.096 tokens con un consumo de cache de aproximadamente 40 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CHISPA-Arges-40M-python | 39,7M | 4.096 | FIM + contexto de repositorio | MIT | Hugging Face |
| CHISPA-20M | ~20M (no confirmado) | 1.024 | FIM | no disponible | Hugging Face (serie CHISPA) |
| CodeParrot (small) | ~110M | 1.024 | Generacion de codigo | no disponible | Hugging Face |

La comparacion con CHISPA-20M procede de la propia model card, que advierte que no es una comparacion controlada (distinto tamano, contexto y volumen de entrenamiento). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion, no un asistente de codigo: no sigue instrucciones ni escribe funciones a partir de un enunciado.
- Solo completa el hueco entre prefijo y sufijo; el uso fuera de ese formato producira resultados degradados.
- Solo soporta Python; no hay evidencia de soporte para otros lenguajes.
- Ventana de contexto limitada a 4.096 tokens, lo que restringe el tamano de los Repo-Packs que caben en el prompt.
- Riesgo de alucinacion en identificadores y APIs: la evaluacion reporta un 4,3 % de nombres fuera de ambito entre los archivos que compilan, y solo un 7,9 % de completados exactos en cursores.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse solo con repositorios de licencia permisiva, puede infrarrepresentar patrones de codigo de proyectos con otras licencias.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo se distribuye como artefacto de investigacion sin garantias.
- La cabeza MTP no se incluye en los pesos publicados, por lo que no puede reproducirse el entrenamiento completo solo con el checkpoint.
- La particion de evaluacion y el protocolo Arges-Eval son especificos del autor; las cifras no son directamente comparables con benchmarks publicos.
- El tokenizador requiere usar `add_special_tokens=False` y detener la generacion en cualquiera de los 8 tokens de control para evitar salidas corruptas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esraderey/chispa-arges-40m-python
- Repositorio de la serie CHISPA y RFCs: https://github.com/esraderey/chispa
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Filtro educativo: https://huggingface.co/HuggingFaceTB/python-edu-scorer
