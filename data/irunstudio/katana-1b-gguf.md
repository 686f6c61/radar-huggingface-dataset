# iRunStudio/Katana-1B-GGUF

## Resumen

Katana-1B-GGUF es la distribucion en formato GGUF del modelo base OpenBlade/Katana-1B, un modelo de lenguaje de 1.223.233.608 parametros (aproximadamente 1,2 mil millones) desarrollado por OpenBlade Lab y empaquetado por iRun Studio para inferencia local en GPU y Apple Silicon (Metal). Se trata de un modelo fundacional (base), no ajustado por instrucciones, orientado a tareas de continuacion y autocompletado de texto, con una ventana de contexto de 4096 tokens y entrenamiento exclusivamente en ingles.

La relevancia de esta publicacion radica en que emplea una arquitectura personalizada denominada `fuser`, que incorpora componentes propios como `ctx_gate`, `GaussianMod`, una base RoPE `theta^2` y un manejo especifico de prefijos con espacios en el tokenizador BPE. Esto implica que no funciona con builds estandar de llama.cpp, sino que requiere una compilacion parcheada por OpenBlade o el runtime de iRun Studio. El paquete ofrece cuatro niveles de cuantizacion K-quant (Q8_0, Q6_K, Q4_K_M y Q2_K) que van desde 1,21 GiB hasta 489 MiB, lo que lo hace viable en hardware muy modesto.

El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas, y esta pensado para escenarios de inferencia en el borde (edge), macOS e iOS donde el espacio de almacenamiento y la RAM son limitados. Su tamano reducido y su naturaleza de modelo base lo posicionan como una pieza para experimentacion con la arquitectura `fuser` mas que como un asistente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `fuser` (transformer con componentes propios: `ctx_gate`, `GaussianMod`, RoPE con base `theta^2`) |
| Parametros totales | 1.223.233.608 (aproximadamente 1,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | Q8_0 (8 bits), Q6_K (6 bits K-quant), Q4_K_M (4 bits K-quant Medium), Q2_K (2 bits K-quant) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base original se distribuye en safetensors |
| Version | v0.1.0, step 701.000 |
| Tamano del repo | 3,6 GB |
| Modelo base | OpenBlade/Katana-1B |

## Arquitectura y entrenamiento

Katana-1B emplea una arquitectura propia denominada `fuser`, que el autor describe como un transformer con modificaciones especificas: una compuerta de contexto (`ctx_gate`), un modulo de modulacion gaussiana (`GaussianMod`), una base RoPE elevada al cuadrado (`theta^2`) para el codificado posicional y un tratamiento particular de prefijos con espacios en el tokenizador BPE. Estos elementos obligan a usar un build de llama.cpp parcheado por OpenBlade o el runtime de iRun Studio, ya que las implementaciones estandar no reconocen la arquitectura.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica explicitamente que se trata de un modelo fundacional sin ajuste por instrucciones, lo que sugiere un entrenamiento puramente de modelado de lenguaje (prediccion del siguiente token). Para obtener las curvas de entrenamiento, las notas de portabilidad y las especificaciones completas de arquitectura, el autor remite a la model card del modelo base OpenBlade/Katana-1B.

## Capacidades

- Generacion de texto y continuacion de secuencias (autocompletado), que es su funcion principal al ser un modelo base.
- Razonamiento y codigo: no se documentan capacidades especificas ni resultados que las respalden; al ser un modelo base de 1,2 B, su desempeno en estas tareas no esta validado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no esta ajustado por instrucciones.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Inferencia local en GPU y Apple Silicon (Metal) mediante llama.cpp parcheado o iRun Studio.

## Casos de uso

- Experimentacion con la arquitectura `fuser`: el modelo permite a investigadores probar los componentes propios (`ctx_gate`, `GaussianMod`, RoPE `theta^2`) en un entorno de inferencia local controlado, comparando su comportamiento con transformers convencionales.
- Autocompletado de texto en editores y herramientas de escritura: al ser un modelo base de continuacion, puede integrarse en editores para sugerir continuaciones de frases en ingles con baja latencia gracias a su tamano reducido.
- Inferencia en el borde (edge) y dispositivos con recursos limitados: la cuantizacion Q4_K_M (744 MiB) y Q2_K (489 MiB) permiten desplegarlo en moviles, Raspberry Pi o portatiles sin GPU dedicada.
- Desarrollo de aplicaciones macOS e iOS: el runtime de iRun Studio esta orientado a Apple Silicon, de modo que el modelo puede empaquetarse en apps nativas que requieran generacion de texto offline.
- Generacion de texto offline y con privacidad: al ejecutarse localmente sin llamadas a la nube, es adecuado para prototipos donde los datos no deben salir del dispositivo.
- Base para fine-tuning posterior: al ser un modelo fundacional con licencia Apache 2.0, sirve como punto de partida para ajustes supervisados o DPO orientados a tareas concretas en ingles.
- Pruebas de portabilidad de llama.cpp: util para validar builds parcheados y verificar la compatibilidad de la arquitectura `fuser` con distintas plataformas de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo base OpenBlade/Katana-1B para consultar benchmarks y curvas de entrenamiento, pero estos datos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,5 GB con Q8_0; 1,0-1,2 GB con Q6_K; 0,8-1,0 GB con Q4_K_M; 0,5-0,7 GB con Q2_K (incluyendo overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo con holgura, aunque el modelo esta sobredimensionado para hardware de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp parcheado por OpenBlade (obligatorio por la arquitectura `fuser`), runtime de iRun Studio en Apple Silicon; no es compatible con builds estandar de vLLM, TGI u Ollama sin portabilidad previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Katana-1B-GGUF | 1,22 B | 4096 | Apache 2.0 | GGUF | Arquitectura `fuser` propia; requiere llama.cpp parcheado |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | safetensors, GGUF | Arquitectura Llama estandar; amplio soporte en llama.cpp, vLLM y Ollama |
| Llama 3.2 1B | 1,24 B | 128 000 | Llama 3.2 Community License | safetensors, GGUF | Modelo instructivo con contexto muy superior; licencia con restricciones |
| Qwen2.5-1.5B | 1,54 B | 32 768 | Apache 2.0 | safetensors, GGUF | Multilingue y con variante instructiva; soporte amplio de runtimes |

La comparativa se basa en caracteristicas publicas de modelos de tamano similar; no se dispone de datos de rendimiento comparativo para Katana-1B en la informacion proporcionada. La principal diferencia de Katana-1B frente a las alternativas es su arquitectura no estandar, que limita la compatibilidad con herramientas de inferencia convencionales.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde a ordenes ni mantiene formato conversacional de forma fiable; solo continua texto.
- Entrenado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Ventana de contexto limitada a 4096 tokens, inferior a la de modelos contemporaneos de tamano similar.
- Arquitectura `fuser` no estandar: requiere un build parcheado de llama.cpp o el runtime de iRun Studio; no funciona con vLLM, TGI, Ollama ni llama.cpp estandar sin portabilidad.
- Riesgo de alucinacion y de generar contenido incoherente o repetitivo, especialmente con cuantizaciones agresivas como Q2_K.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo base entrenado con datos no especificados, puede reproducir sesgos presentes en su corpus.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero se recomienda conservar los avisos de licencia y atribucion.
- El modelo tiene muy pocas descargas y likes (691 descargas, 3 likes en el momento de la consulta), lo que indica escasa validacion por parte de la comunidad.
- Para produccion, conviene evaluar el modelo base OpenBlade/Katana-1B y sus notas de portabilidad antes de adoptar esta distribucion cuantizada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/iRunStudio/Katana-1B-GGUF
- Modelo base: https://huggingface.co/OpenBlade/Katana-1B
- Model card del modelo base: https://huggingface.co/OpenBlade/Katana-1B/blob/main/README.md
- Guia de integraciones: https://huggingface.co/OpenBlade/Katana-1B/tree/main/integrations
- OpenBlade Lab: https://www.openblade.org
- iRun Studio: https://www.irun.studio
