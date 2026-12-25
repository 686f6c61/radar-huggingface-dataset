# DenizDius/Bilge-9B-Talimat-GGUF

## Resumen
Bilge-9B-Talimat-GGUF es la version cuantizada en formato GGUF del modelo Bilge-9B-Talimat, un modelo de instrucciones y chat orientado al turco desarrollado por DenizDius a partir del modelo base BILGEM-AI/Bilge-9B-base (asociado al proyecto BILGEM y con arquitectura derivada de Qwen3, segun las etiquetas del repositorio). El modelo resuelve la necesidad de un asistente conversacional de calidad en turco, un idioma con menos oferta de modelos abiertos instruidos que el ingles, manteniendo ademas capacidad de conversacion en ingles.

La relevancia de este repositorio reside en que redistribuye los pesos originales en cuantizaciones optimizadas con una matriz de importancia (imatrix) especifica para el turco, con variantes `compat` pensadas para herramientas que aun no reconocen el pre-tokenizador `bilge`. Leeccion de cuantizacion oscila entre IQ4_XS (5,00 GB) y Q8_0 (9,60 GB) para un modelo de 9.031.693.312 parametros, lo que permite ejecutarlo en tarjetas graficas de 6 a 16 GB con perdidas meditadas frente a BF16.

El contexto operativo documentado es de 8192 tokens (aunque las etiquetas lo relacionan con la familia Qwen3), el formato de chat es ChatML con soporte de tool calling y el modelo dispone de un modo de razonamiento opcional activado mediante el sufijo `/think`. La licencia es la propia del proyecto, `bilge-community-1.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3 (etiqueta `qwen3`); familia transformer, detalles de capas y atencion no disponibles |
| Parametros totales | 9.031.693.312 (9B) segun metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (contexto recomendado; se anaden ~1,2 GB de VRAM) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (variantes normales y `compat`) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (`other`) |
| Formato de pesos | GGUF (con imatrix turco; cuantizados a partir de BF16) |

Otras especificaciones:
- Tamano del repositorio: 410,1 GB (incluye todas las cuantizaciones y archivos auxiliares).
- Cuantizaciones compatibles con llama.cpp, Ollama, LM Studio, Jan y KoboldCpp mediante variantes `compat`.
- Descargas registradas: 15.865; likes: 8.

## Arquitectura y entrenamiento

El modelo base BILGEM-AI/Bilge-9B-base utiliza una arquitectura de la familia Qwen3 (segun las etiquetas `qwen3` y `qwen35` mencionadas en la documentacion sobre tokenizacion), con 9.031.693.312 parametros y un pre-tokenizador propio denominado `bilge`. No se dispone de informacion detallada sobre numero de capas, dimensiones de atencion, tipo de atencion (estandar, GQA o linear) ni presupuesto de entrenamiento en tokens.

El ajuste de instrucciones (Bilge-9B-Talimat) se realizo mediante SFT combinando datasets turcos e ingleses mixtos: AlicanKiraz0/Turkce-Atlas-Instruct, MarulAI/Marul-SFT-TR, serhatkagans/turkish-chat-sft-v4, cisimcik/turkish-chat-max-25k, barandinho/turkish-reasoning-distilled-sft, ituperceptron/turkish-math-186k, allenai/tulu-3-sft-mixture y HuggingFaceTB/smoltalk2. No se documenta el uso de RLHF, DPO o recompensas adicionales. La cuantizacion GGUF se ha realizado con una matriz de importancia (imatrix) generada sobre texto turco y cada cuantizacion ha sido evaluada frente a BF16 en puntuacion media.

Una innovacion tecnica destacable es el tratamiento del tokenizador: las variantes `compat` emplean una regla `llama-bpe` que preserva los sufijos turcos (`'da`, `'den`, etc.), de modo que en un corpus de 357.000 caracteres de Wikipedia turca solo el 0,022 % de los tokens difiere de la segmentacion oficial, frente al 0,88 % en `llama-bpe` estandar y el 4,5 % en `qwen2`/`qwen35`. Las versiones recientes de llama.cpp (b13209), Ollama (0.40.23) y LM Studio (motor 2.87.0) reconocen el pre-tokenizador `bilge` de forma nativa.

## Capacidades

- Generacion de texto y conversacion multi-turno en turco e ingles con formato de chat ChatML.
- Modo de razonamiento opcional activado con el sufijo `/think`; el modelo genera su traza dentro de etiquetas think antes de la respuesta final.
- Soporte de tool calling y function calling, con un chat template preparado que incluye exploraciones de herramientas.
- Capacidades agenticas y de razonamiento multi-paso en grado limitado (el modo de razonamiento `/think` es opcional y no esta activado por defecto).
- Conocimientos reforzados de matematicas en turco gracias al dataset ituperceptron/turkish-math-186k y al dataset distilado de razonamiento en turco.
- Generacion de codigo y soporte de llamadas a funciones, principalmente a traves de tulu-3 y smoltalk2 (no se detallan benchmarks especificos de codigo).
- Capacidad multilingue limitada a tr y en; no hay evidencia de soporte de otras lenguas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente en turco: el modelo puede sostener conversaciones multi-turno de hasta 8192 tokens de contexto con herramientas de funcion (por ejemplo, consultar pedidos o cambios de estado), adecuado por su alineacion al turco y su compensacion de suffijos.
- Asistencia en matematicas y ciencias para estudiantes turcos: el modo `/think` permite trazas de razonamiento paso a paso; con `repeat_penalty` en 1,0 y `temperature` 0,6 se obtuvieron 15 de 16 correctas en preguntas sencillas segun la documentacion del autor.
- Generacion de codigo y automatizacion en turco: el soporte de tool calling permite integrar el modelo en pipelines donde el agente invoque APIs internas en respuesta a peticiones en turco.
- Integracion en entornos de desarrollo local con Ollama o LM Studio: dado su rango de cuantizaciones (5,00-9,60 GB) se puede ejecutar en portatiles con 8 GB de VRAM y servir a equipos de desarrollo en turco sin salida a la nube.
- Traduccion y redaccion asistida turco-ingles: util como asistente para redactar correos, resumenes o documentacion bilingue en contextos con datos privados locales.
- Chat integrado en aplicaciones de escritorio: distribucion como archivo GGUF compatible con llama.cpp y LM Studio para asistentes de escritura o editores con soporte de contexto local.
- Evaluacion de investigacion en LLM turcos: el repositorio publica cuantizaciones con imatrix turco y mediciones frente a BF16, lo que lo hace adecuado como referencia para estudios comparativos de tokenizacion y cuantizacion en lenguas con morfologia aglutinante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica mediciones internas de fidelidad de cuantizacion frente a BF16 y resultados de pruebas propias de razonamiento matematico y deteccion de bucles, que se resumen a continuacion.

| Prueba interna | Resultado documentado |
|---|---|
| Perdida media de IQ4_XS frente a BF16 | 0,0 +- 0,4 puntos |
| Perdida media de Q4_K_M frente a BF16 | -0,4 +- 0,3 puntos |
| Perdida media de Q5_K_M frente a BF16 | -0,4 +- 0,3 puntos |
| Perdida media de Q5_K_S frente a BF16 | +0,1 +- 0,3 puntos |
| Perdida media de Q6_K frente a BF16 | -0,3 +- 0,3 puntos |
| Perdida media de Q8_0 frente a BF16 | +0,1 +- 0,2 puntos |
| Diferencias de tokenizacion en 357.000 caracteres de Wikipedia turca (`compat`) | 0,022 % frente a segmentacion oficial |
| Diferencias de tokenizacion (`llama-bpe` estandar) | 0,88 % |
| Diferencias de tokenizacion (`qwen2`/`qwen35`) | 4,5 % |
| 13 integrales turcas con `repeat_penalty` 1,1 | 41 % de respuestas en bucle con LaTeX corrupto |
| 13 integrales turcas con `repeat_penalty` 1,0 | 3 % de bucles |
| 16 preguntas matematicas simples con `/think` (1,1) | 0 correctas |
| 16 preguntas matematicas simples con `/think` (1,0) | 15 correctas |
| Respuestas con etiquetas think limpias (aprox. 32 respuestas) | 30 de 32 |

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: 5,00 GB (IQ4_XS), 5,27 GB (Q4_K_S), 5,53 GB (Q4_K_M), 6,29 GB (Q5_K_S), 6,44 GB (Q5_K_M), 7,42 GB (Q6_K) y 9,60 GB (Q8_0). Anadir aproximadamente 1,2 GB para el contexto de 8192 tokens.
- Tarjetas recomendadas por el autor segun memoria disponible: 6 GB para IQ4_XS; 8 GB para Q4_K_M; 12 GB para Q5_K_M (recomendada); 16 GB para Q6_K; 16 GB o mas para Q8_0.
- Compatibilidad con GPU de consumo: si, en tarjetas de 8 GB (por ejemplo con Q4_K_M) y superiores; en 6 GB solo con IQ4_XS. No se especifican modelos concretos como RTX 4090 ni A100/H100.
- Opciones de despliegue documentadas: Ollama (`ollama run hf.co/DenizDius/Bilge-9B-Talimat-GGUF:Bilge-9B-Talimat-compat-Q4_K_M.gguf`), llama-server (`llama-server -hf DenizDius/Bilge-9B-Talimat-GGUF:Q5_K_M -c 8192 -ngl 99 --jinja --temp 0.6 --top-p 0.9 --repeat-penalty 1.0`), LM Studio via hub (`lms get seafortune/bilge-9b-talimat`), Jan y KoboldCpp con archivos `compat`. Se menciona tambien vLLM en las recomendaciones de generacion con `presence_penalty=0.5` para respuestas largas con `/think`.
- Requisitos de version mencionados: llama.cpp b13209 o superior, Ollama 0.40.23 o superior y LM Studio con motor 2.87.0 o superior para usar los archivos sin sufijo `compat`.
- Latencia y throughput estimados: no disponibles.
- Parametros de generacion recomendados: `temperature=0.6`, `top_p=0.9`, `repeat_penalty=1.0`, maximo 2048 tokens nuevos (4096 con `/think`), contexto 8192. Se desaconseja DRY y `presence_penalty` distinto de 0,5 en razonamiento largo.

## Comparativa con modelos similares

No hay datos comparativos oficiales publicados frente a otros modelos. A continuacion se resumen las diferencias con alternativas del mismo rango (segun especificaciones y etiquetas disponibles, no con resultados de benchmarks).

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Bilge-9B-Talimat-GGUF | 9,03B | 8192 tokens | bilge-community-1.0 | GGUF | Turco/ingles, chat con tool calling y `/think` opcional |
| Qwen3-8B (referencia de la familia citada) | no disponible en esta ficha | no disponible | no disponible | safetensors/GGUF | Multilingue general, MoE/razonamiento |
| Modelos de chat instruidos de 7-9B de proposito general (por ejemplo Llama-3.x-8B-Instruct) | no disponible en esta ficha | no disponible | licencias comunitarias distintas | GGUF | Chat multilingue sin especializacion turca |

La ventaja cuantificada de este repositorio frente a modelos generalistas es el tratamiento del tokenizador turco: 0,022 % de divergencias con la segmentacion oficial frente a 0,88 % en `llama-bpe` y 4,5 % en `qwen2`/`qwen35`. No existen mediciones publicas que permitan comparar calidad de respuesta o rendimiento en MMLU/equivalentes.

## Limitaciones y advertencias

- Sesgo lingu"istico: el modelo esta entrenado solo en turco e ingles; su comportamiento en castellano u otros idiomas no esta documentado y se espera degradado.
- Riesgo de alucinacion: no se publican benchmarks de factualidad; los resultados propios se centran en matematicas y simulacion conversacional.
- Dependencia del tokenizador: usar variantes `compat` es obligatorio en versiones antiguas de llama.cpp, Ollama y LM Studio; si no, aparece el error `unknown pre-tokenizer type: 'bilge'` y la tokenizacion se degrada.
- Sensibilidad a los parametros: con `repeat_penalty` mayor que 1,0 el modelo repite y corrompe LaTeX en problemas matematicos (41 % de bucles en 13 integrales), empeora la calidad de `/think` y falla respuestas con etiquetas think. Con LM Studio la importacion manual del archivo ignora las recomendaciones y fija 1,1 y 0,8, lo que empeora el resultado sin corregir la configuracion.
- Modo `/think`: viene desactivado por defecto; en `compat` no esta disponible la marca `enable_thinking`, por lo que LM Studio no puede activar razonamiento siempre.
- Contexto limitado a 8192 tokens; las etiquetas `qwen3` insinu"an capacidades mayores pero no estan garantizadas ni documentadas en esta version.
- Uso comercial: la licencia `bilge-community-1.0` es distinta y sus terminos completos estan en el archivo LICENSE del repositorio; se desconoce en esta ficha el alcance exacto relativo a uso comercial, redistribucion y atribucion. Antes de uso productivo hay que leer el LICENSE del repo.
- Formato del chat: ChatML; cualquier integracion que use otro formato pierde calidad. En LM Studio Bionic el chat se envia con instrucciones y herramientas en ingles fijas por la aplicacion, lo que puede alterar el comportamiento.
- Reinicio recomendado: si el modelo entra en bucle o genera contenido corrupto, se debe abrir una nueva conversacion; el historial contaminado afecta a los siguientes turnos.
- Tamano del repositorio: 410,1 GB por la acumulacion de cuantizaciones; la descarga selectiva de un solo archivo es obligatoria en entornos con espacio limitado.
- Version de fecha: la informacion de version corresponde al 22 de diciembre de 2026; las versiones de llama.cpp/Ollama/LM Studio evolucionan y las restricciones de compatibilidad pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/DenizDius/Bilge-9B-Talimat-GGUF
- Modelo base (padre de la cuantizacion): https://huggingface.co/DenizDius/Bilge-9B-Talimat
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Modelo base original cuantizado: https://huggingface.co/BILGEM-AI/Bilge-9B-base (variante cuantizada etiquetada en metadatos)
- Repositorio del proyecto: https://github.com/Denizdius/bilge-9b-talimat
- Pagina de LM Studio Hub: https://lmstudio.ai/seafortune/bilge-9b-talimat
- Descarga clasica de LM Studio: https://lmstudio.ai/download
- Papel o informe tecnico: no disponible
- Datasets de entrenamiento citados:
  - https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
  - https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
  - https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v4
  - https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
  - https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
  - https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
  - https://huggingface.co/datasets/barandinho/turkish-reasoning-distilled-sft
  - https://huggingface.co/datasets/ituperceptron/turkish-math-186k
- Archivos internos del repositorio citados en la model card: `SHA256SUMS`, `Modelfile`, `examples.md`, `LICENSE`.
