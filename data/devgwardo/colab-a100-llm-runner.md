# DevGwardo/colab-a100-llm-runner

## Resumen

Colab A100 LLM Runner es un kit de lanzamiento (no un modelo de pesos) publicado por el usuario DevGwardo bajo licencia MIT. Su funcion es convertir una sesion de GPU A100 de Google Colab en un endpoint local compatible con la API de OpenAI, para que herramientas de desarrollo como Cursor, OpenCode o cualquier cliente OpenAI apunten a `http://127.0.0.1:18100/v1` sin necesidad de claves SSH, port forwarding ni cuadernos de Colab. El repositorio no contiene pesos propios: es infraestructura que descarga y sirve modelos GGUF de terceros mediante `llama-server`.

El kit esta orientado a flujos agenticos donde varios agentes de codigo comparten una sola GPU detras de un unico puerto localhost. Incluye control de coste (calcula horas restantes segun el ritmo de consumo de unidades de computo de Colab), teardown verificado con `stop.ps1` y un relay local que inyecta una clave API aleatoria por sesion, de modo que el tunel publico de Cloudflare queda autenticado mientras que localhost no requiere credenciales.

La relevancia actual del proyecto reside en su enfoque de arquitectura "totalmente desacoplada": ante la rotura del proxy SSH de Colab a finales de 2026, el autor sustituyo la conexion SSH por `colab exec` mas un tunel Cloudflare efimero, con un keepalive que evita el apagado por inactividad del kernel (~90 minutos). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que confirma que no aloja artefactos pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (kit de despliegue); sirve modelos GGUF via llama.cpp / llama-server |
| Parametros totales | No disponible (depende del modelo servido; el perfil por defecto usa un MoE de 26B) |
| Parametros activos | No disponible (perfil por defecto: 3.4B activos) |
| Longitud de contexto | Hasta 256K totales en el perfil por defecto (2 slots de 131K) |
| Tipos de cuantizacion | GGUF: UD-Q4_K_XL (perfil vision), Q4_K_M (perfiles coder), Q5_K_M (perfil prose) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (descargados en tiempo de ejecucion desde Hugging Face) |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica pesos: es una cadena de scripts de orquestacion. `start.ps1` (Windows PowerShell con Git Bash) invoca `start.sh`, que crea la sesion mediante `colab exec` y ejecuta `provision.sh` en la VM. Ese script compila una version fijada de llama.cpp con CUDA `sm_80`, descarga el GGUF con `aria2c` a 8 conexiones y arranca `llama-server` con autenticacion por clave en `127.0.0.1:8081`. En paralelo se levanta un tunel rapido de `cloudflared` en la VM y un relay local en Python (`relay.py`) que escucha en `127.0.0.1:18100` e inyecta la cabecera `Authorization` con una clave aleatoria por sesion.

Las decisiones de ingenieria documentadas responden a fallos reales: el commit de llama.cpp esta fijado porque la evolucion de flags upstream (`-fa on`, `--spec-type`, flags de razonamiento) rompio un arranque en frio; `aria2c` reduce la descarga de un GGUF de ~18 GB de 5-8 minutos a ~2 minutos; `--cache-reuse 256` reutiliza el prefijo compartido del prompt de sistema (~7K tokens) que los agentes reenvian en cada turno; el puerto 8081 evita el 8080 reservado por el servicio interno de Colab; y el keepalive hace ping cada 40 minutos para evitar el teardown por inactividad. No hay datos de entrenamiento, RLHF ni innovaciones de modelado propias, ya que el kit no entrena modelos.

## Capacidades

- Servir cualquier GGUF de Hugging Face mediante parametros `-Model`, `-File`, `-Ctx` y `-Parallel`.
- Exponer un endpoint compatible con la API de OpenAI en `127.0.0.1:18100/v1`, consumible por Cursor, OpenCode o cualquier cliente OpenAI.
- Perfiles preconfigurados: vision por defecto (modelo MoE de 26B con 3.4B activos, 2 slots de 131K), coder rapido (Qwen3-Coder-30B-A3B, 4 slots de 96K en A100 80GB), coder economico (mismo modelo en A100 40GB, 2 slots de 131K) y prose profundo (Qwen3.8-27B Q5_K_M con decodificacion especulativa MTP).
- Soporte de vision en el perfil por defecto (respuesta a imagen medida en 2.4 s).
- Soporte de tool calling y flujos agenticos multi-paso a traves del modelo servido, no del kit.
- Gestion de multiples agentes concurrentes sobre una sola GPU (hasta 4 slots en el perfil coder).
- Control de coste: `start.ps1` y `status.ps1` muestran horas restantes al ritmo de consumo actual.
- Teardown verificado: `stop.ps1` detiene relay y keepalive, apaga la VM y comprueba que no quedan asignaciones activas.
- Keepalive automatico del kernel de Colab cada 40 minutos.

## Casos de uso

- Desarrollo asistido por agentes en local: apuntar Cursor u OpenCode a `127.0.0.1:18100/v1` para que varios agentes de codigo compartan una unica A100, con reutilizacion de cache KV del prompt de sistema comun y sin gestionar claves API en el cliente.
- Codificacion en produccion con perfil rapido: el perfil coder sobre A100 80GB alcanza 153.8 tok/s en un solo agente y 237.7 tok/s agregados con 4 agentes, adecuado para pipelines de generacion y revision de codigo con multiples workers concurrentes.
- Procesamiento de vision bajo demanda: el perfil por defecto responde a consultas sobre imagenes en ~2.4 s, util para tareas de descripcion, extraccion o analisis de capturas en flujos de trabajo puntuales.
- Prototipado de bajo coste: el perfil coder en A100 40GB es aproximadamente un 26% mas barato por hora que el de 80GB, apropiado para iteraciones donde el throughput no es critico.
- Evaluacion de modelos GGUF sin infraestructura propia: cualquier GGUF de Hugging Face puede servirse pasando `-Model` y `-File`, lo que permite comparar cuantizaciones y familias de modelos en una sesion de Colab.
- Redaccion y generacion de prosa larga: el perfil prose usa Qwen3.8-27B Q5_K_M con decodificacion especulativa MTP y alcanza 124.5 tok/s en un unico slot, adecuado para tareas de generacion extensa.
- Demostraciones y pruebas de integracion: el relay local sin credenciales y el tunel autenticado permiten montar un endpoint temporal para validar integraciones de clientes OpenAI sin exponer la clave en el codigo.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de throughput del kit, no resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) de los modelos servidos.

| Perfil | GPU | Throughput medido | Notas |
|---|---|---|---|
| Vision (Inkling-2-Mini 26B MoE, 3.4B activos, UD-Q4_K_XL) | A100 40GB | ~50 tok/s en un slot; 2.4 s por respuesta a imagen | 2 slots de 131K |
| Coder (Qwen3-Coder-30B-A3B, Q4_K_M) | A100 80GB high-mem | 153.8 tok/s un agente; 237.7 tok/s agregados con 4 agentes | 4 slots de 96K |
| Coder economico (mismo modelo) | A100 40GB | Mismo modelo; ~26% mas barato por hora | 2 slots de 131K |
| Prose (Qwen3.8-27B, Q5_K_M + MTP) | A100 40GB | 124.5 tok/s con decodificacion especulativa | Slot unico |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU: A100 40GB (perfiles vision, coder economico y prose) o A100 80GB high-mem (perfil coder rapido); el kit esta disenado para la A100 de Google Colab con entitlement Pro o Pro+.
- VRAM estimada para inferencia: no disponible de forma explicita; el perfil por defecto descarga un GGUF de ~18 GB en cuantizacion UD-Q4_K_XL y opera en A100 40GB con 2 slots de 131K de contexto.
- GPU de consumo: no soportada por el diseno del kit, que depende de sesiones A100 de Colab; no se documenta compatibilidad con RTX 4090 ni similares.
- Despliegue: llama.cpp con build fijado (CUDA `sm_80`), `llama-server` con autenticacion por clave, relay local en Python y tunel `cloudflared`; no se mencionan vLLM, TGI ni Ollama.
- Arranque en frio: ~40 minutos en la primera ejecucion (compilacion de llama.cpp y descarga del modelo); ~15 minutos en arranques posteriores gracias a la cache sin Drive.
- Coste: A100 80GB high-mem a 10.99 unidades de computo por hora; A100 40GB a 8.16 CU/h; L4 a 2.33 CU/h (referencia).
- Latencia y throughput: ver tabla de benchmarks; el kit aplica `--cache-reuse 256` y repeat penalty 1.0 en perfiles coder para evitar degradacion en codigo.

## Comparativa con modelos similares

El repositorio es un kit de despliegue, no un modelo, por lo que la comparacion se establece con alternativas de orquestacion y servicio de LLM en GPU remota.

| Alternativa | Enfoque | Contexto / concurrencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| Colab A100 LLM Runner | Scripts PowerShell + `colab exec` + tunel Cloudflare + relay local | Hasta 4 slots; 256K totales en perfil por defecto | MIT | Repositorio Hugging Face, 0 descargas |
| Servidores de inferencia autoalojados (vLLM, TGI) | Servidor de alto rendimiento sobre GPU propia | Configurable; requiere infraestructura propia | Codigo abierto | Ampliamente adoptados |
| Ollama / llama.cpp local | Ejecucion local en GPU de consumo | Limitado por VRAM local | MIT / GPL | Muy extendidos |
| Notebooks manuales de Colab | Cuaderno interactivo con tunel SSH o ngrok | Manual, sin control de coste ni teardown verificado | Variable | Generico |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni modelo propio; la calidad, los sesgos y el riesgo de alucinacion dependen enteramente del GGUF servido en cada perfil.
- Dependencia de Windows con Git Bash para los scripts PowerShell; no se documenta soporte para macOS ni Linux como cliente.
- Dependencia de una suscripcion de Colab con entitlement A100 y de la CLI `google-colab-cli` con OAuth previo.
- La URL publica del tunel rota en cada arranque en frio; el relay la lee de `.tunnel-state.json`, pero cualquier integracion externa que la capture manualmente quedara obsoleta.
- El proxy SSH de Colab dejo de adjuntarse a sesiones GPU a finales de 2026; el kit mitiga esto con `colab exec`, pero sigue dependiendo de la estabilidad de la plataforma de Colab y de `cloudflared`.
- El commit de llama.cpp esta fijado: actualizar sin probar puede romper el arranque por cambios de flags upstream.
- El keepalive evita el teardown por inactividad (~90 minutos), pero no protege frente a limites de cuota o reinicios forzados de la plataforma.
- El perfil por defecto usa un modelo "abliterated/uncensored", lo que implica ausencia de filtros de seguridad; no es adecuado para exposicion publica sin controles adicionales.
- La licencia MIT cubre el kit, no los modelos GGUF descargados, cuyas licencias deben verificarse por separado antes de uso comercial.
- Sin datos de benchmarks academicos ni de idiomas soportados; el rendimiento depende del modelo servido y de la carga concurrente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/DevGwardo/colab-a100-llm-runner
- Modelo del perfil por defecto (Inkling-2-Mini abliterated GGUF): https://huggingface.co/huihui-ai/Huihui-Inkling-2-Mini-abliterated-GGUF
- Modelo del perfil coder (Qwen3-Coder-30B-A3B abliterated GGUF): https://huggingface.co/mradermacher/Huihui-Qwen3-Coder-30B-A3B-Instruct-abliterated-GGUF
- CLI de Google Colab: https://pypi.org/project/google-colab-cli/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- cloudflared: https://github.com/cloudflare/cloudflared
