# 0xBrandon/Decision-WAF-V1-0.8B

## Resumen

Decision-WAF-V1-0.8B es un clasificador compacto de peticiones HTTP disenado para actuar como motor de decision de un web application firewall (WAF). Lo desarrolla 0xBrandon y se construye como un fine-tuning supervisado de Qwen/Qwen3.5-0.8B-Base, un modelo de lenguaje de aproximadamente 853 millones de parametros. Su tarea es concreta: recibe una unica peticion HTTP (metodo, ruta, query y cabeceras, sin inspeccionar el cuerpo) y responde con un unico token en forma de letra que codifica la categoria de la peticion, desde benigna hasta distintas clases de ataque.

El modelo resulta relevante porque demuestra que un clasificador pequeno, cuantizado a Q8_0 en unos 812 MB, puede ofrecer veredictos por peticion en una sola pasada hacia delante con latencias de decenas de milisegundos en GPU y subsegundo en hardware de consumo (Apple M4). Frente a alternativas mas grandes como h2o-lightning-4b o d1-3B, el autor reporta un mejor F1 y, sobre todo, un mejor recall a tasas de falsos positivos muy bajas, un regimen critico para un WAF en produccion.

La propuesta no pretende sustituir a la proteccion tradicional: se presenta explicitamente como una capa de defensa en profundidad, una senal adicional junto a TLS, autenticacion y copias de seguridad. El modelo se distribuye con licencia Apache 2.0 y esta pensado para servirse mediante llama.cpp con metadatos de decision embebidos en el GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-0.8B-Base), fine-tuning LoRA fusionado, cabeza de clasificacion de un token |
| Parametros totales | 852.985.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF, ~812 MB); pesos safetensors en el repo |
| Idiomas soportados | no disponible (la tarea opera sobre peticiones HTTP, no sobre lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (HF) y GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B-Base y se adapta mediante LoRA con rango r=64 y alpha=128, lo que supone aproximadamente 43 millones de parametros entrenables que posteriormente se fusionan en los pesos base. La clasificacion se realiza mediante una lectura de un unico token de respuesta: la perdida se calcula solo sobre el token de respuesta, que corresponde a una letra asociada a una de las ocho categorias (benign, auth_abuse, file_access, injection, other_attack, recon, ssrf_redirect, xss). El entrenamiento se ejecuto durante 3988 pasos (unas 12,4 horas) en una unica RTX 4000 SFF Ada.

El conjunto de datos consta de aproximadamente 129 000 peticiones HTTP etiquetadas. El conjunto de evaluacion se mantuvo estrictamente separado mediante huellas de linea de peticion, valor de query y valor de cabecera, lo que reduce el riesgo de fuga de datos. La model card no detalla la composicion exacta del dataset ni si hubo fases de RLHF o DPO; el enfoque descrito es de aprendizaje supervisado con etiquetas de categoria. La innovacion practica reside en el empaquetado: el GGUF incluye metadatos de decision y una plantilla de chat especifica que permite al servidor exponer un endpoint de scoring de probabilidades.

## Capacidades

- Clasificacion de peticiones HTTP en ocho categorias: benign, auth_abuse, file_access, injection, other_attack, recon, ssrf_redirect y xss.
- Inspeccion de metodo, ruta, query y cabeceras de la peticion; el cuerpo de la peticion queda fuera del alcance en el modo actual.
- Veredicto de bloqueo o permiso en una sola pasada hacia delante, con umbral ajustable sobre la puntuacion de ataque (1 − p(benign)).
- Deteccion de payloads transportados en cabeceras, como Log4Shell o Shellshock.
- Manejo correcto de peticiones benignas con clientes no navegador, URLs de servicios conocidos en parametros y terminos de busqueda con aspecto de codigo.
- Servicio mediante llama.cpp (llama-server, build ≥ 11822) con endpoint `/v1/systemone` para el scoring.
- No dispone de capacidades generativas, de razonamiento multi-paso, tool calling ni vision utilizables; su salida es un unico token de clasificacion.

## Casos de uso

- Filtrado perimetral de peticiones en el edge: el modelo se coloca delante de servicios reales y decide bloquear o permitir cada peticion en una sola pasada, con un umbral configurable (recomendado entre 0.001 y 0.05) que permite priorizar recall o falsos positivos segun el servicio.
- Deteccion de ataques en cabeceras: inspecciona cabeceras HTTP y detecta payloads de Log4Shell o Shellshock que viajan fuera del cuerpo, un vector que muchos WAF basados solo en cuerpo o en reglas no cubren bien.
- Capa de defensa en profundidad: se despliega como una senal adicional junto a TLS, autenticacion y copias de seguridad, aportando un veredicto probabilistico que se combina con reglas y otros sistemas.
- Proteccion de APIs con clientes no navegador: al manejar correctamente peticiones de clientes automatizados y URLs de servicios conocidos en parametros, encaja en APIs donde el trafico legitimo no se parece al de un navegador.
- Despliegue en hardware de consumo o edge de bajo coste: con ~812 MB en Q8_0 y latencias de ~30 ms por clase en una RTX 4000 SFF Ada, puede ejecutarse en nodos modestos o junto a servidores de aplicacion.
- Monitorizacion y auditoria de trafico: al producir una distribucion de probabilidad sobre categorias, permite registrar y analizar patrones de ataque sin bloquear, util para ajustar umbrales antes de activar el bloqueo.
- Clasificacion de recon y escaneo: detecta trafico de reconocimiento (20 de 30 casos en la evaluacion a umbral 0.9) para alimentar sistemas de alerta temprana.

## Benchmarks y rendimiento

La evaluacion se realizo sobre un conjunto de 299 peticiones (145 benignas, 154 ataques) con el mismo arnes para todos los modelos. La puntuacion de ataque se define como 1 − p(benign).

Barrido de umbral (recall de ataque / tasa de falsos positivos):

| Umbral | h2o-lightning-4b | d1-3B | Decision-WAF-V1-0.8B |
|---|---|---|---|
| 0.05 | 1.000 / 1.000 | 1.000 / 1.000 | 0.838 / 0.007 |
| 0.10 | 0.994 / 0.517 | 1.000 / 0.945 | 0.831 / 0.007 |
| 0.20 | 0.968 / 0.248 | 0.994 / 0.621 | 0.825 / 0.007 |
| 0.35 | 0.961 / 0.221 | 0.909 / 0.159 | 0.825 / 0.000 |
| 0.50 | 0.955 / 0.207 | 0.799 / 0.055 | 0.799 / 0.000 |
| 0.70 | 0.922 / 0.152 | 0.636 / 0.028 | 0.792 / 0.000 |
| 0.80 | 0.903 / 0.131 | 0.565 / 0.007 | 0.773 / 0.000 |
| 0.90 | 0.896 / 0.055 | 0.461 / 0.000 | 0.766 / 0.000 |
| 0.95 | 0.857 / 0.041 | 0.338 / 0.000 | 0.747 / 0.000 |

Mejor F1 por modelo:

| Modelo | Mejor F1 | Umbral | P / R / FPR | Mejor recall con FPR ≤ 1% |
|---|---|---|---|---|
| h2o-lightning-4b | 0.920 | 0.90 | 0.945 / 0.896 / 0.055 | ninguno (FPR minimo 4.1%) |
| d1-3B | 0.883 | 0.35 | 0.859 / 0.909 / 0.159 | 0.565 |
| Decision-WAF-V1-0.8B | 0.936 | 0.001 | 0.979 / 0.896 / 0.021 | 0.851 |

Recall por etiqueta a umbral 0.9: auth_abuse 3/8, ssrf_redirect 5/10, recon 20/30, injection 51/63. No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 812 MB para los pesos en Q8_0; con overhead de contexto y servidor, menos de 2 GB en la practica.
- GPU recomendadas: RTX 4000 SFF Ada (latencia reportada de ~30 ms por clase), A100 o H100 para mayor throughput en agregacion de trafico; tambien valida cualquier GPU consumer con al menos 2-3 GB libres.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060 y superiores; tambien en Apple Silicon (M4, ~0,67 s de mediana).
- Opciones de despliegue: llama.cpp (llama-server, build ≥ 11822) con el endpoint `/v1/systemone`; los pesos safetensors permiten conversion propia, excluyendo los tensores especulativos NextN (`--no-nextn`).
- Latencia y throughput: ~0,67 s de mediana en Apple M4 y ~30 ms por clase en RTX 4000 SFF Ada; el throughput agregado no esta publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Mejor F1 | Recall con FPR ≤ 1% | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision-WAF-V1-0.8B | 853 M | 0.936 | 0.851 | Apache 2.0 | Hugging Face + GGUF |
| h2o-lightning-4b | 4 B (aprox.) | 0.920 | ninguno (FPR minimo 4.1%) | no disponible | reporte decision-waf-eval |
| d1-3B | 3 B (aprox.) | 0.883 | 0.565 | no disponible | reporte decision-waf-eval |

El modelo de 0.8 B supera en F1 a alternativas de mayor tamano y, de forma mas marcada, en el regimen operativo de bajos falsos positivos, donde h2o-lightning-4b no alcanza el 1% de FPR y d1-3B se queda en 0.565 de recall. La comparativa se limita al conjunto de evaluacion del autor y a los reportes oficiales de decision-waf-eval; no hay datos de benchmarks independientes.

## Limitaciones y advertencias

- Sesgo conservador: infravalora ataques entregados por clientes de aspecto normal contra endpoints normales; el recall por etiqueta a umbral 0.9 es bajo en auth_abuse (3/8) y ssrf_redirect (5/10).
- Solo cabeceras: los ataques transportados en el cuerpo de la peticion quedan fuera del alcance del modo de inspeccion actual.
- Entrenado con datos curados y sinteticos: el desplazamiento de distribucion (nuevas aplicaciones, formas de API inusuales, codificaciones) puede mover el error en ambas direcciones; requiere monitorizacion y reentrenamiento.
- Un clasificador WAF puede ser evadido y puede clasificar mal; debe usarse como una capa, mantener registros de auditoria y nunca como unica proteccion entre internet y un servicio vulnerable.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea con consecuencias operativas (bloqueo de trafico legitimo o permisividad ante ataques).
- La model card no documenta sesgos linguisticos ni de otro tipo, ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- El endpoint de decision depende de que los metadatos `qwen35.decision.*` y la plantilla `systemone` esten presentes en el GGUF; sin ellos no se registran los endpoints de decision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xBrandon/Decision-WAF-V1-0.8B
- Repositorio decision-waf: https://github.com/0x4272616E646F6E/decision-waf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
