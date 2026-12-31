# Dr8g0nZ/Qwen3.8-27B-EfficientThink-Uncensored-K3-Opus5-Grok4.6-GPT5.6Sol-SFT-SimPO-DFlash2-GGUF

## Resumen

Qwen3.8-27B-EfficientThink-Uncensored-K3-Opus5-Grok4.6-GPT5.6Sol-SFT-SimPO-DFlash2-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.8-27B en su variante "EfficientThink Uncensored", publicada por el usuario Dr8g0nZ a partir del repositorio principal en BF16/FP8 del autor nerkyor. El modelo deriva de la familia Qwen y ha sido sometido a un pipeline de ajuste (SFT, SimPO) orientado a eliminar restricciones de rechazo ("uncensored") y a mejorar el razonamiento eficiente.

La relevancia de esta publicacion reside en la combinacion de tres elementos: cuantizaciones mixtas de muy baja precision (desde Q2-LynnStyle hasta Q8_0) verificadas con comprobaciones de SHA256 remoto, soporte de decodificacion especulativa DFlash2 integrada en llama.cpp, y una evaluacion por nivel de cuantizacion sobre GPQA, MMLU y LiveCodeBench que permite elegir el compromiso entre tamano y calidad con datos medidos.

El tamano del repositorio es de 132,3 GB e incluye todos los niveles de cuantizacion publicados junto con los borradores Q8_0 y Q4_K_M necesarios para DFlash2. El alcance del recuento de parametros (27B) no ha sido verificado por Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8 (base del repositorio principal no verificada) |
| Parametros totales | 27B (segun el nombre del modelo; alcance no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 262.144 tokens en la configuracion de referencia (8 slots x 32.768 tokens) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5-LynnStyle, Q4-LynnStyle, Q3-LynnStyle, Q2-LynnStyle (precisions mixtas GSQ/RCO/IQ); borradores Q8_0 y Q4_K_M para DFlash2 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Repositorio principal | BF16 / FP8 (nerkyor/Qwen3.8-27B-EfficientThink-Uncensored-K3-Opus5-Grok4.6-GPT5.6Sol-SFT-SimPO-DFlash2) |
| Tamano en disco | 132,3 GB (todas las cuantizaciones) |
| Servidor de referencia | llama.cpp con soporte DFlash2 (commit b10f9ca58c89 o posterior) |

## Arquitectura y entrenamiento

El modelo se construye sobre la familia Qwen3.8-27B y ha sido ajustado mediante SFT y SimPO (preferencia sin recompensa) segun indica el nombre del repositorio. La variante "EfficientThink" incorpora un modo de pensamiento eficiente que la documentacion describe como conservado en las plantillas Jinja y argumentos XH explicados en las instrucciones de lanzamiento; no se detallan en la informacion disponible los datos de entrenamiento concretos, el numero de tokens, la composicion del dataset ni los detalles de los ajustes realizados.

La innovacion tecnica principal de esta publicacion es el soporte de DFlash2 como mecanismo de decodificacion especulativa fuera del modelo: en lugar de usar el camino MTP interno, se carga un borrador externo (Q8_0 o Q4_K_M) con `--spec-type draft-dflash`, `--spec-draft-n-max 7` y `--spec-draft-n-min 0`. Las cuantizaciones LynnStyle emplean precisiones mixtas (etiquetas GSQ, RCO, IQ) que el autor describe como verificadas con readback remoto de rutas, tamanos en bytes y SHA256 LFS en cuatro repositorios. El autor afirma no haber observado bucles estrictos en las evaluaciones revisadas entre Q2 y Q8.

## Capacidades

- Generacion de texto y razonamiento conversacional en ingles y chino.
- Modo de pensamiento eficiente ("EfficientThink") que preserva el modo thinking si se usan `--jinja` y los argumentos de plantilla XH indicados.
- Generacion y resolucion de problemas de codigo (evaluado en LiveCodeBench).
- Razonamiento cientifico y de dominio (evaluado en GPQA) y conocimiento general (evaluado en MMLU).
- Decodificacion especulativa con DFlash2 mediante borradores externos Q8_0 o Q4_K_M.
- Despliegue en servidor con hasta 8 slots paralelos y 32.768 tokens de contexto por slot.
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia local en equipos con memoria limitada: las cuantizaciones Q2-LynnStyle y Q3-LynnStyle permiten ejecutar un modelo de 27B en GPU de consumo o estaciones con memoria unificada, con puntuaciones evaluadas de 84,34% y 86,87% en GPQA respectivamente.
- Despliegue de servidor multiusuario: la configuracion medida de 8 slots x 32.768 tokens (262.144 tokens totales) permite atender cuatro u ocho peticiones concurrentes (C4/C8) con llama-server.
- Aceleracion de la generacion en produccion: el uso de DFlash2 con un borrador Q8_0 o Q4_K_M reduce el coste de decodificacion especulativa sin depender del camino MTP interno.
- Evaluacion comparativa de cuantizaciones: los datos de GPQA, MMLU y LiveCodeBench por nivel Q2-Q8 permiten seleccionar el equilibrio calidad/tamano adecuado para cada presupuesto de VRAM.
- Asistencia de programacion en editor: las puntuaciones de 74-78% en LiveCodeBench 100 indican utilidad para autocompletado y resolucion de problemas de codigo en entornos personales.
- Prototipado de agentes conversacionales: el cliente Lynn Agent v0.87.0 se distribuye emparejado con los paquetes Q2-LynnStyle / Q3-LynnStyle + DFlash2, con plugins como Expert Roundtable y fuentes MCP como Kimi Datasource.
- Investigacion sobre alineacion y censura: al ser un modelo "uncensored" con licencia Apache 2.0, sirve para estudiar el efecto de SFT y SimPO sobre el comportamiento de rechazo.
- Traduccion y tareas bilingues: soporte de ingles y chino para generacion y resumen.

## Benchmarks y rendimiento

Tabla de evaluaciones por nivel de cuantizacion publicada por el autor (cada nivel publicado y verificado con SHA256):

| Nivel | GPQA (198) | MMLU (500) | LiveCodeBench (100) |
|---|---:|---:|---:|
| Q8_0 | 164/198 (82,83%) | 447/500 (89,40%) | 74/100 (74,00%) |
| Q6_K | 171/198 (86,36%) | 440/500 (88,00%) | 78/100 (78,00%) |
| Q5-LynnStyle | 164/198 (82,83%) | 438/500 (87,60%) | 75/100 (75,00%) |
| Q4-LynnStyle | 166/198 (83,84%) | 443/500 (88,60%) | 74/100 (74,00%) |
| Q3-LynnStyle | 172/198 (86,87%) | 435/500 (87,00%) | 78/100 (78,00%) |
| Q2-LynnStyle | 167/198 (84,34%) | 416/500 (83,20%) | 75/100 (75,00%) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor advierte que el tamano de los pesos no equivale al requisito total de memoria en tiempo de ejecucion.
- Tamano del repositorio completo: 132,3 GB, repartido entre los seis niveles de cuantizacion y los dos borradores DFlash2.
- GPU recomendadas: no se especifica una lista concreta; el autor menciona DGX Spark y hardware Apple Silicon para la validacion de Lynn Agent, y el ejemplo de compilacion usa CUDA.
- GPU de consumo: no se confirma compatibilidad concreta; las cuantizaciones Q2 a Q5 apuntan a perfiles de menor memoria, pero no hay cifras de VRAM publicadas.
- Opciones de despliegue: llama.cpp oficial (commit b10f9ca58c89 o compatible, con soporte DFlash2); no se aportan datos sobre vLLM, Ollama o TGI.
- Configuracion de referencia: `--ctx-size 262144` con 8 slots de 32.768 tokens; en equipos de menor memoria se recomienda reducir a 1 slot con 32.768 tokens.
- Latencia y throughput: no disponibles en la informacion entregada mas alla de la referencia a mediciones C4/C8 que no se cuantifican.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (Q2-Q8 GGUF) | 27B (no verificado) | hasta 262.144 tokens | GPQA 82-87%, MMLU 83-89%, LCB 74-78% | Apache 2.0 | GGUF |
| Repositorio principal BF16/FP8 (nerkyor) | mismo modelo | no disponible | no disponible | Apache 2.0 | BF16 / FP8 |
| Alternativas de la familia Qwen de tamano equivalente | no disponibles en la informacion | no disponible | no disponible | no disponible | no disponible |

No hay datos de otros modelos comparables en la informacion proporcionada; la unica comparacion directa disponible es entre los distintos niveles de cuantizacion del propio modelo.

## Limitaciones y advertencias

- Modelo "uncensored": el comportamiento de rechazo esta deliberadamente reducido, lo que implica riesgo alto de producir contenido sensible o inapropiado; no se recomienda su uso sin capas de moderacion.
- Riesgo de alucinacion: no hay datos especificos sobre tasas de alucinacion; los benchmarks publicados no cubren tareas abiertas de generacion.
- Idiomas limitados a ingles y chino; no se documenta rendimiento en castellano.
- El contexto maximo de 262.144 tokens exige configuracion multislot; reducir slots y contexto invalida las metricas C4/C8 publicadas.
- Alineacion con puntos de control especificos de llama.cpp: se requiere un build que incluya DFlash2 (merge 2026-08-27, commit b10f9ca58c89 o posterior); versiones anteriores no cargaran el modelo correctamente.
- Procedencia: el autor del GGUF (Dr8g0nZ) difiere del autor del repositorio principal (nerkyor); conviene verificar la correspondencia de pesos.
- Sin descargas ni valoraciones publicadas en el momento de la consulta.
- El numero de parametros y el tamano exacto de los pesos no estan verificados por la plataforma.
- Licencia Apache 2.0 permite uso comercial con atribucion, pero el comportamiento "uncensored" puede entrar en conflicto con politicas de proveedores o con requisitos legales segun jurisdiccion.
- No hay evidencia documentada sobre soporte de tool calling ni integracion con agentes en la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Dr8g0nZ/Qwen3.8-27B-EfficientThink-Uncensored-K3-Opus5-Grok4.6-GPT5.6Sol-SFT-SimPO-DFlash2-GGUF
- Repositorio principal BF16/FP8: https://huggingface.co/nerkyor/Qwen3.8-27B-EfficientThink-Uncensored-K3-Opus5-Grok4.6-GPT5.6Sol-SFT-SimPO-DFlash2
- Merge de soporte DFlash2 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/27816
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Release Lynn Agent v0.87.0: https://github.com/MerkyorLynn/Lynn/releases/tag/v0.87.0
- Repositorio legacy de Lynn: https://github.com/LynnMerkyor/Lynn/releases/tag/v0.87.0
- Gitee de Lynn: https://gitee.com/merkyor/Lynn/releases/tag/v0.87.0
- Instalador Windows: https://download.merkyorlynn.com/downloads/Lynn-0.87.0-Windows-Setup.exe
- Instalador macOS arm64: https://download.merkyorlynn.com/downloads/Lynn-0.87.0-macOS-arm64.dmg
- Instalador macOS x64: https://download.merkyorlynn.com/downloads/Lynn-0.87.0-macOS-x64.dmg
- Paquete CLI: https://download.merkyorlynn.com/downloads/cli/lynn-cli-0.87.0.tgz
