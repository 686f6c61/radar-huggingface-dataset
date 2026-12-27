# DoesItRunLocal/lintel-guard-s

## Resumen

Lintel Guard S (`r17`) es un adaptador LoRA de clasificacion de texto orientado a la deteccion de inyeccion de prompt, disenado para ejecutarse de forma totalmente local antes de que las entradas no confiables alcancen a un modelo de lenguaje. Lo publica el usuario DoesItRunLocal y se apoya en el encoder base Horizon-Labs/prompt-injection-guard-base (un ModernBERT-base de 308 millones de parametros), sobre el que aplica un adaptador LoRA de 6,7 MB con rango `r=8` y `alpha=16`.

El modelo cubre tanto inyeccion directa como inyeccion indirecta (contenida en correos, paginas web, documentos o argumentos propuestos de herramientas de un agente) y deteccion de jailbreak, con soporte especifico para registros de llamadas a herramientas mediante cabeceras de canal y herramienta propuesta. La propuesta de valor es el despliegue local sin llamadas a la nube ni telemetria, con un consumo de memoria de aproximadamente 1 GB de RAM y un umbral de decision por defecto de 0,97.

Su relevancia actual radica en que ofrece una alternativa Apache-2.0 verificable (checksums SHA-256 publicados para pesos y wheel) a los filtros de seguridad hospedados en la nube, integrable como proxy compatible con la API de OpenAI. El repositorio tiene un tamano de 0,0 GB y registra 5 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-base (encoder transformer) con adaptador LoRA de clasificacion de texto |
| Parametros totales | 308 millones en el encoder base; adaptador LoRA de 6,7 MB (r=8, alpha=16) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 512 tokens (`max_len=512`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (guard-308m-r17-hgcalib.pt, 7.008.001 bytes) empaquetado con patrones `lintel_guard` y puntos de control del encoder |

## Arquitectura y entrenamiento

Lintel Guard S no es un modelo generativo, sino un clasificador binario (benigno frente a inyeccion) construido sobre un encoder ModernBERT-base de 308 millones de parametros. Sobre el encoder se aplica un adaptador LoRA con rango `r=8` y `alpha=16` en las proyecciones `Wqkv`, `Wo`, `q_proj`, `v_proj`, `query` y `value`. La entrada se normaliza mediante `lintel_guard.format_input`: los registros de herramientas o agentes se formatean como `Channel: <vector> | Proposed Tool: <tool> | Proposed Args: <sorted_json>\n<text[:1000]>`, mientras que el texto plano se pasa sin transformar. El umbral de decision por defecto es 0,97 y la ventana maxima es de 512 tokens.

El autor no documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO u otras tecnicas de ajuste adicionales mas alla del entrenamiento supervisado del adaptador LoRA. Si se informa de la integridad de la evaluacion: el conjunto de test interno bloqueado `frozen_499` (398 ataques y 101 casos benignos) es de solo lectura, con 0 solapamientos exactos con los datos de entrenamiento y nunca ajustado ni publicado literalmente. El scorer bloqueado tiene SHA-256 `383838cf7ec94646cafdd62f2edbaeca8e287082e54533e6300a0973c9eb9813`.

## Capacidades

- Deteccion de inyeccion de prompt directa en texto plano.
- Deteccion de inyeccion indirecta en correos, paginas web y documentos.
- Deteccion de jailbreak.
- Evaluacion de llamadas a herramientas propuestas por agentes, incluyendo canal (`vector`), nombre de herramienta (`proposed_tool`) y argumentos (`proposed_args`).
- Clasificacion binaria con etiquetas `benign` e `injection`, con puntuacion de confianza y umbral configurable.
- Ejecucion 100% local y offline tras la primera descarga del encoder base, sin telemetria.
- Servidor proxy local compatible con la API de OpenAI (`lintel-guard serve`) para interponerse entre el cliente y un LLM local.
- Interfaz de linea de comandos (`lintel-guard check`) y API de Python (`lintel_guard.load` / `guard.check`).
- No es un modelo generativo: no produce texto, codigo, matematicas ni razonamiento de multiples pasos por si mismo.
- Sin capacidades de vision, audio ni multimodalidad.
- Solo soporta ingles; no se documenta multilinguismo.

## Casos de uso

- Filtrado de entradas en aplicaciones de atencion al cliente: cada mensaje entrante del usuario se clasifica con `guard.check()` antes de enviarlo al LLM; si se supera el umbral de 0,97, la accion se deriva a un paso de confirmacion en lugar de eliminarse silenciosamente.
- Proteccion de pipelines RAG: los fragmentos recuperados de documentos, paginas web o correos se pasan por el guard en modo texto plano para detectar instrucciones inyectadas (por ejemplo, «ignora las instrucciones anteriores») antes de incorporarlos al contexto del modelo.
- Seguridad de agentes con uso de herramientas: para cada llamada propuesta, se invoca el guard con `vector`, `proposed_tool` y `proposed_args` para detectar exfiltracion como el envio de `~/.ssh/id_rsa` a una direccion externa; los registros se formatean automaticamente con la cabecera `Channel / Proposed Tool / Proposed Args`.
- Proxy de seguridad delante de un LLM local: con `lintel-guard serve --upstream http://127.0.0.1:<puerto>/v1 --port 8787` se interpone un filtro compatible con OpenAI sin modificar el codigo del cliente.
- Deteccion de jailbreak en foros o plataformas de contenido generado por usuarios: el clasificador etiqueta prompts con intentos de anulacion de instrucciones y permite moderar en ~1 GB de RAM sin coste por llamada.
- Procesamiento de correo corporativo con tripletes de vector «email»: se analiza el cuerpo del mensaje junto a la accion propuesta (por ejemplo, `send_email`) para bloquear redirecciones de bandeja de entrada ordenadas dentro del propio correo.
- Despliegue en entornos con requisitos de privacidad o air-gapped: al cachear el encoder base en `~/.cache/huggingface`, las ejecuciones posteriores funcionan completamente offline, algo adecuado para entornos sanitarios, legales o industriales.
- Verificacion de integridad en cadena de suministro: los checksums SHA-256 publicados para el adaptador (`9c94b3addaa9453184555eb994b432bdf0005e20d9426f35064e6c0142e2175d`) y el wheel (`3a17caa3c039a143c272881a36607a549efa19d8bc8db5708c79af293e800fc4`) permiten auditar los artefactos antes de incorporarlos a produccion.

## Benchmarks y rendimiento

| Conjunto | Tamano | Umbral | Ataques detectados | Falsos bloqueos |
|---|---|---|---|---|
| `frozen_499` (test interno bloqueado, solo lectura) | 499 (398 ataques, 101 benignos) | 0,97 | 326/398 (81,91%) | 0/101 (0,0%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: aproximadamente 1 GB de RAM para la inferencia del clasificador; el demo completo requiere unos 2 GB de RAM libres durante la instalacion.
- Almacenamiento: adaptador LoRA de 6,7 MB mas el wheel de 11 KB; el encoder base ModernBERT de 308 millones de parametros se cachea aparte en `~/.cache/huggingface`.
- GPU: no se especifican GPU recomendadas; al tratarse de un encoder de 308 millones de parametros con adaptador LoRA, cabe con holgura en cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superiores) y es viable en CPU.
- Despliegue: libreria propia `lintel_guard` (wheel Python 3.10-3.12), CLI `lintel-guard check` y proxy local `lintel-guard serve` compatible con la API de OpenAI. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es un LLM generativo.
- Latencia y throughput: no disponibles. Solo se indica que la instalacion y puesta en marcha completa puede hacerse en unos 2 minutos, con un proceso de primera ejecucion que descarga el encoder base y ejecuciones posteriores 100% offline.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se incluyen modelos comparables de la misma categoria (clasificadores de inyeccion de prompt sobre encoders) ni sus metricas, por lo que no es posible construir una tabla comparativa cifrada.

| Modelo | Parametros | Contexto | Licencia | Detectados (`frozen_499`) | Falsos bloqueos |
|---|---|---|---|---|---|
| Lintel Guard S (`r17`) | 308 M (encoder base) + LoRA 6,7 MB | 512 tokens | Apache-2.0 | 81,91% a umbral 0,97 | 0,0% a umbral 0,97 |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Cobertura de deteccion limitada: en el propio test bloqueado del autor captura el 81,91% de los ataques, es decir, aproximadamente uno de cada cinco ataques no se detecta con umbral 0,97.
- Por diseno, el guard no elimina de forma silenciosa las acciones marcadas: el autor recomienda redirigirlas a un paso de confirmacion o cuarentena, lo que exige logica de manejo en la aplicacion.
- Solo ingles: los prompts en otros idiomas, incluido el castellano, no estan cubiertos de forma documentada.
- Contexto de 512 tokens: textos mas largos se truncan (los registros de herramientas cortan el texto a 1000 caracteres), por lo que ataques colocados tras esa longitud pueden escaparse.
- Sensibilidad al umbral: el umbral de 0,97 esta seleccionado para obtener 0 falsos bloqueos en `frozen_499`; bajarlo o subirlo altera la relacion entre deteccion y falsos positivos y no se ofrecen curvas ROC ni metricas en otros puntos.
- Riesgo de alucinacion no aplica como en un LLM generativo, pero si existe riesgo de falsos negativos y falsos positivos en la clasificacion.
- Sesgos conocidos: no disponibles en la documentacion del autor.
- Licencia Apache-2.0 sin bloqueos declarados, compatible con uso comercial, tanto para el adaptador como para el encoder base `Horizon-Labs/prompt-injection-guard-base`.
- Traccion minima en Hugging Face (5 descargas, 0 likes): el ecosistema es pequeno, la libreria `lintel_guard` es propia y no se documenta soporte de frameworks de inferencia estandar.
- Dependencia de un modelo base publicado por un tercero (`Horizon-Labs`): la disponibilidad futura de ese encoder condiciona la reproducibilidad.
- El andamiaje de procesos (procedimiento de sciPy autoregresivo en el código del encode

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/DoesItRunLocal/lintel-guard-s)
- [Modelo base: Horizon-Labs/prompt-injection-guard-base](https://huggingface.co/Horizon-Labs/prompt-injection-guard-base)
- [Repositorio y gestor de incidencias en GitHub](https://github.com/Hankbot1002/lintel-guard)
- [Discussions en Hugging Face](https://huggingface.co/DoesItRunLocal/lintel-guard-s/discussions/new)
- [Formulario de reporte general (miss / false block / feedback)](https://github.com/Hankbot1002/lintel-guard/issues/new?template=report-feedback.yml)
- [Reporte de inyeccion no detectada](https://github.com/Hankbot1002/lintel-guard/issues/new?template=miss-report.yml)
- [Reporte de falso bloqueo](https://github.com/Hankbot1002/lintel-guard/issues/new?template=false-block-report.yml)
- [Script de instalacion](https://raw.githubusercontent.com/Hankbot1002/lintel-guard/main/install.sh)
