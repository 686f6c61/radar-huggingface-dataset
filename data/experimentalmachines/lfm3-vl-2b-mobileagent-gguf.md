# experimentalmachines/LFM3-VL-2B-MobileAgent-GGUF

## Resumen

LFM3-VL-2B-MobileAgent-GGUF es la distribucion en formato GGUF del modelo experimentalmachines/LFM3-VL-2B-MobileAgent, un ajuste fino de LiquidAI/LFM3-VL-2B orientado a la actuacion como agente autonomo sobre interfaces graficas de telefonia Android. Lo desarrolla el colectivo ExperimentalMachines y esta pensado para ejecutarse con llama.cpp en movil o en equipos de bajos recursos, consumiendo capturas de pantalla como entrada y emitiendo acciones sobre la UI. El modelo resuelve el problema de controlar un dispositivo Android a partir de objetivos en lenguaje natural, sin depender de APIs internas ni de accesibilidad del sistema.

Tecnicamente es un modelo vision-lenguaje de aproximadamente 1.730 millones de parametros (1.728.801.600 segun los pesos en safetensors del modelo base), con el proyector visual heredado de LFM3-VL-2B sin modificar y un decodificador de lenguaje ajustado sobre demostraciones grabadas. La ventana de contexto practica en las evaluaciones publicadas es de 8.192 tokens, con un maximo de 1.024 tokens por imagen y una historia textual limitada a 8 pasos. Se distribuye bajo la licencia LFM Open License v1.0, heredada de LiquidAI.

Su relevancia actual reside en que es uno de los pocos modelos abiertos de agentes moviles con cuantizacion Q4_K_M reproducible byte a byte, evaluado sobre semillas reservadas de AndroidWorld y empaquetado para llama-server con soporte multimodal. Para desarrolladores e investigadores que quieran experimentar con agentes GUI en Android sin infraestructura de servidor, representa una opcion autocontenida de 1,3 GB de repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (transformer multimodal con proyector visual); detalles internos no disponibles |
| Parametros totales | 1.728.801.600 (modelo base en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en la configuracion de evaluacion (`-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje); Q8_0 (proyector visual) |
| Idiomas soportados | Ingles (objetivos y prompts en `en`) |
| Licencia | LFM Open License v1.0 (`lfm1.0`) |
| Formato de pesos | GGUF (Q4_K_M y mmproj Q8_0); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

El modelo sigue la estela de LFM3-VL-2B de LiquidAI: un transformer multimodal con una torre visual y un proyector que mapea caracteristicas de imagen al espacio del decodificador de lenguaje. El ajuste fino realizado por ExperimentalMachines no toca la torre visual ni el proyector: el archivo `mmproj-LFM3-VL-2B-Q8_0.gguf` es identico al publicado por LiquidAI. El entrenamiento se realizo exclusivamente sobre demostraciones grabadas de interaccion con telefonos Android, sin interaccion en vivo con dispositivos durante el proceso. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion practica del repositorio es la reproducibilidad del pipeline de cuantizacion: se documenta la version exacta de llama.cpp (`cd959bae9`) y el procedimiento `convert_hf_to_gguf.py` → F16 → `llama-quantize Q4_K_M`, que reproduce el GGUF de forma determinista. El formato de razonamiento empleado en las evaluaciones es `deepseek` (etiquetas think), y la inferencia se configura con `--image-max-tokens 1024`, `-np 1` y `-ngl 99`. La historia textual se limita a 8 pasos, lo que acota el contexto efectivo independientemente de la ventana de 8.192 tokens.

## Capacidades

- Generacion de acciones sobre UI movil a partir de capturas de pantalla y un objetivo en lenguaje natural.
- Razonamiento multimodal imagen-texto: interpreta la pantalla y decide el siguiente paso.
- Modo de razonamiento con etiquetas think (formato `deepseek` en llama.cpp).
- Entrada de una unica captura de pantalla por paso, sin memoria visual mas alla del historial textual de 8 pasos.
- Soporte de conversacion multi-turno dentro de ese historial acotado.
- Capacidad de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: si, disenado explicitamente como agente GUI de pasos discretos.
- Capacidades multilingues: limitadas al ingles.
- Capacidades de audio o vision mas alla de capturas de pantalla: no disponible.

## Casos de uso

- Automatizacion de tareas repetitivas en Android: el modelo recibe una captura y un objetivo ("abrir ajustes y activar el modo avion") y emite la accion correspondiente, adecuado por su tamano de 2B y su cuantizacion Q4_K_M que cabe en movil.
- Investigacion en agentes GUI: banco de pruebas reproducible para comparar politicas de actuacion sobre AndroidWorld, gracias a la semilla de evaluacion reservada y al pipeline de cuantizacion documentado.
- Pruebas de regresion de interfaces moviles: un agente que navega flujos de la app y verifica que los elementos esperados aparecen en pantalla, usando la captura como unica fuente de verdad.
- Prototipado de asistentes de accesibilidad: dado que opera solo con capturas y sin APIs de accesibilidad, sirve para explorar tecnicas de interpretacion visual de UI en entornos controlados.
- Educacion y demos de IA multimodal: el repo de 1,3 GB y la configuracion de llama-server permiten montar una demo local en portatil sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: al ser un GGUF reproducible byte a byte, es util como referencia para medir el impacto de Q4_K_M frente al modelo base en tareas de agente.
- Despliegue en dispositivos de bajos recursos: con `-ngl 99` y Q4_K_M, encaja en telefonos de gama media para experimentos de agente local sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones sobre semillas reservadas de AndroidWorld y remite a `docs/results.md` del repositorio GitHub del proyecto, pero no se incluyen cifras numericas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,3 GB para los pesos Q4_K_M mas el proyector Q8_0; con overhead de contexto de 8.192 tokens, el consumo total ronda los 2-3 GB.
- Cabe en GPU consumer: si, en cualquier GPU con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.).
- GPU recomendadas para produccion: RTX 4090, A100 o H100 no son necesarias; el modelo esta disenado para ejecucion en movil o en portatiles.
- Despliegue: llama.cpp (llama-server) es la via documentada y evaluada; Ollama y otros frontends basados en llama.cpp son compatibles en principio, aunque no se han validado en la informacion disponible. vLLM y TGI no soportan GGUF multimodal de esta forma de manera estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-GGUF | 1,73 B | 8.192 tokens | GGUF Q4_K_M | LFM Open License v1.0 | Agente GUI Android |
| LiquidAI/LFM3-VL-2B-GGUF | ~2 B | no disponible | GGUF | LFM Open License v1.0 | Vision-lenguaje general |
| experimentalmachines/LFM3-VL-2B-MobileAgent | 1,73 B | no disponible | safetensors | LFM Open License v1.0 | Agente GUI Android (base del GGUF) |

El modelo se diferencia de su base LiquidAI por el ajuste fino sobre demostraciones de Android, mientras que comparte torre visual y proyector. No se dispone de datos de benchmarks para comparar rendimiento numerico con alternativas.

## Limitaciones y advertencias

- Modelo de investigacion: no debe operar de forma desatendida en un telefono con cuentas reales, mensajes o pagos.
- Solo acepta objetivos en ingles y una unica captura por paso; no hay memoria visual mas alla de los 8 pasos de historial textual.
- Entrenado unicamente sobre demostraciones grabadas, nunca sobre interaccion en vivo con un dispositivo, lo que puede provocar comportamientos fuera de distribucion ante estados de UI no vistos.
- Riesgo de alucinacion en la identificacion de elementos de pantalla y en la seleccion de acciones.
- Licencia LFM Open License v1.0: revisar las restricciones de uso comercial antes de desplegar en produccion.
- Idiomas distintos del ingles no estan soportados.
- El GGUF solo se ha validado con una version concreta de llama.cpp (`cd959bae9`); otras versiones pueden alterar el comportamiento.

## Enlaces

- Modelo GGUF: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-GGUF
- Modelo base: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Modelo original de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- GGUF de LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B-GGUF
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Documentacion de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
- Guia de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Licencia: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-GGUF/blob/main/LICENSE
