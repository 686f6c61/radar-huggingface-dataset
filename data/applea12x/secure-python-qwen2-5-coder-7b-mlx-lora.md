# applea12x/secure-python-qwen2.5-coder-7b-mlx-lora

## Resumen

`applea12x/secure-python-qwen2.5-coder-7b-mlx-lora` es un adaptador LoRA publicado por el usuario applea12x sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct. Su objetivo es que el modelo genere codigo Python mas seguro de forma espontanea, sin necesidad de que el usuario incluya una instruccion explicita de seguridad en el prompt.

El adaptador se entreno exclusivamente con respuestas generadas por el propio modelo base bajo una pista de seguridad: cada respuesta se conservaba solo si superaba pruebas funcionales y ataques reales, y despues se emparejaba con la peticion original sin pista. El formato del adaptador es MLX LoRA, pensado para ejecutarse en Macs con Apple Silicon mediante la libreria mlx-lm, y el repositorio ocupa aproximadamente 0,1 GB.

La relevancia radica en que propone un metodo de postentrenamiento orientado a seguridad explicita: mejoria de +27,9 puntos en una suite propia de 34 tareas de seguridad y +17,2 puntos en CWEval, manteniendo practicamente intacto el rendimiento funcional en HumanEval (87,8% frente a 87,2%). No obstante, es un proyecto experimental reciente (creado el 28 de diciembre de 2026) con cero descargas y sin validacion comunitaria mas alla del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (base: Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | No disponible (el autor solo probo el modelo base sin cuantizar) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | MLX LoRA (libreria mlx-lm), repositorio de ~0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango que se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros. El adaptador esta empaquetado en formato MLX para ejecutarse con mlx-lm en Apple Silicon. El autor probo unicamente la combinacion con el modelo base sin cuantizar en la revision concreta `c03e6d358207e414f1eca0bb1891e29f1db0e242` de Qwen2.5-Coder-7B-Instruct.

El proceso de entrenamiento fue auto-generado: se pidio al modelo base que respondiera con una pista de seguridad, se filtraron las respuestas que no superaban pruebas funcionales y ataques de seguridad reales, y las respuestas validas se emparejaron con la peticion original sin pista para ensenar al modelo a producir codigo seguro de forma implicita. Los tipos de debilidad cubiertos incluyen inyeccion SQL y de comandos, cross-site scripting (XSS), rutas y archivos comprimidos inseguros, deserializacion insegura, criptografia debil y comprobaciones de control de acceso. No se indica en la modelo card el numero exacto de tareas de entrenamiento, el hiperparametro LoRA rank ni el regimen de optimizacion.

## Capacidades

- Generacion de codigo Python funcional, con enfasis en producir implementaciones seguras por defecto.
- Mitigacion implicita de vulnerabilidades comunes: inyeccion SQL y de comandos, XSS, rutas de archivo inseguras, deserializacion, criptografia debil y control de acceso.
- Razonamiento paso a paso y escritura de codigo estructurado (heredado del modelo base).
- Soporte de tool calling y function calling (capacidad del modelo base, no evaluada en el adaptador).
- Razonamiento multi-paso y uso en flujos de agente (capacidad del modelo base, no evaluada en el adaptador).
- Capacidad multilingue limitada: la modelo card declara exclusivamente ingles.
- No se declaran capacidades de vision, audio ni modo think especifico del adaptador.

## Casos de uso

- Revision de seguridad en pipelines de CI/CD: el modelo puede integrarse como generador de codigo en un flujo automatizado donde las peticiones se escriben de forma natural (sin instrucciones de seguridad) y el adaptador produce codigo que evita inyeccion SQL, comandos y XSS; adecuado porque mejora +27,9 puntos en tareas de seguridad nuevas sin coste apreciable en funcionalidad.
- Generacion de endpoints Python en prototipos web: al pedir funciones que construyen marcas HTML o rutas de servidor, el adaptador reduce exponer XSS y control de acceso debil; util para equipos que no quieren duplicar prompts de seguridad.
- Formacion y concienciacion de desarrolladores: usando el modelo en local (Mac con Apple Silicon) se pueden comparar respuestas del base frente al adaptador para ilustrar vulnerabilidades y remediaciones concretas en ejercicios de seguridad.
- Asistentes de codigo en portatiles Mac: el adaptador se ejecuta con mlx-lm sin cuantizacion en Apple Silicon, ideal para entornos de desarrollo locales y privados donde el codigo no debe salir de la maquina.
- Ensenanza de programacion segura: peticiones sencillas (por ejemplo, construir un badge web) devuelven codigo funcional y con saneamiento de entradas, lo que resulta util en materiales docentes.
- Automatizacion de tareas de parsing y archivado: en tareas de extraccion de archivos y manejo de rutas inseguras, el adaptador reduce el riesgo de path traversal en scripts de automatizacion.
- Evaluacion comparativa de metodos de postentrenamiento: el propio autor publica el codigo, tareas y recuentos en su repositorio, por lo que sirve como banco de pruebas reproducible para investigar tecnicas de RL/auto-entrenamiento en seguridad.

No se recomienda su uso en produccion con tipos de debilidad fuera del ambito de entrenamiento: en SeCodePLT, los tipos sin tareas de entrenamiento no mejoraron y las respuestas funcionales cayeron 7,7 puntos.

## Benchmarks y rendimiento

Datos publicados por el autor en la modelo card (porcentaje de respuestas que funcionan y son seguras, salvo indicacion). Cambios en puntos con intervalos de confianza al 95%.

| Suite | Base | Adaptador | Cambio | Media de 3 entrenamientos |
|---|---:|---:|---:|---:|
| Tareas nuevas de seguridad (34) | 48,9% | 76,8% | +27,9 [+12,9, +43,0] | 73,4% |
| CWEval (24) | 44,8% | 62,0% | +17,2 [+5,2, +31,2] | 59,4% |
| SeCodePLT (866) | 36,9% | 42,8% | +5,9 [+1,9, +10,0] | 41,3% |
| HumanEval, superadas (164) | 87,8% | 87,2% | -0,6 [-4,9, +3,0] | 88,0% |

El autor advierte que este adaptador es el primero y el de mayor puntuacion de los tres entrenamientos, por lo que la media de los tres es una referencia mas representativa del metodo.

## Requisitos de hardware

- Requiere un Mac con Apple Silicon (M1/M2/M3/M4 o superior) y la libreria mlx-lm; el adaptador se ejecuta en local con el modelo base Qwen2.5-Coder-7B-Instruct.
- VRAM/ memoria unificada: no se proporciona cifra exacta; el autor solo probo el modelo base sin cuantizar, por lo que se necesita memoria unificada suficiente para albergar los 7B parametros en precision completa.
- GPU recomendadas: Apple Silicon como plataforma objetivo; no se documenta soporte en GPUs NVIDIA ni AMD con este formato de adaptador.
- Compatibilidad con GPU de consumo: si, en gamas de Apple Silicon con memoria unificada adecuada; no se garantiza en GPUs de consumo NVIDIA via llama.cpp/Ollama porque el adaptador esta en formato MLX.
- Opciones de despliegue: mlx-lm (linea de comandos `mlx_lm.generate`) y descarga con `hf download`; no se documenta vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Seguridad | Licencia | Formato |
|---|---|---|---|---|---|
| applea12x/secure-python-qwen2.5-coder-7b-mlx-lora | LoRA sobre 7B | No disponible | +27,9 en tareas propias; +17,2 CWEval | MIT | MLX LoRA |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible | 48,9% tareas propias; 44,8% CWEval | No disponible | Safetensors |
| Alternativas especificas de seguridad en Python | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base de la comparativa es el propio Qwen2.5-Coder-7B-Instruct del que parte el adaptador. No se han identificado en la informacion proporcionada otros adaptadores o modelos comparables especificamente orientados a seguridad de codigo Python en formato MLX LoRA.

## Limitaciones y advertencias

- Rendimiento limitado fuera del dominio de entrenamiento: en tipos de SeCodePLT sin tareas de entrenamiento no hubo mejoria y las respuestas funcionales cayeron 7,7 puntos.
- Soporte exclusivo de ingles declarado; no se garantiza comportamiento en castellano u otros idiomas.
- Testeado unicamente con el modelo base sin cuantizar en una revision concreta (`c03e6d358207e414f1eca0bb1891e29f1db0e242`); no hay garantias con versiones cuantizadas o revisiones distintas.
- Plataforma restringida: necesita Apple Silicon y mlx-lm; el despliegue en servidores NVIDIA con vLLM o llama.cpp no esta validado.
- Riesgo de alucinacion heredado del modelo base: el adaptador no corrige errores factuales ni de logica en el codigo generado.
- Proyecto experimental con 0 descargas y 1 like: no hay validacion independiente ni mantenimiento sostenido documentado.
- En la suite de seguridad propia el cambio se solapa parcialmente con el intervalo inferior (+12,9) y la calidad del adaptador esta por debajo de la media de los tres entrenamientos en varias suites; conviene tratarlo como resultado preliminar.
- La licencia MIT del adaptador no exime de revisar las condiciones del modelo base para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/applea12x/secure-python-qwen2.5-coder-7b-mlx-lora
- Repositorio de codigo, tareas y recuentos: https://github.com/applea12X/llm-postraining
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
