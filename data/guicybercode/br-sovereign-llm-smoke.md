# guicybercode/br-sovereign-llm-smoke

## Resumen

El modelo `br-sovereign-llm-smoke`, publicado por el usuario `guicybercode` (Guilherme Monteiro, FIAP), es un checkpoint de tipo Llama de tan solo 149.696 parametros, entrenado durante seis pasos de optimizador sobre CPU. No es un modelo de lenguaje utilizable: es un artefacto de ingenieria disenado como fixture de pruebas para validar el pipeline de entrenamiento, interrupcion, reanudacion, exportacion y carga del proyecto BR Sovereign LLM. La model card lo declara explicitamente como "engineering artifact only" y desaconseja su uso para generacion, evaluacion o cualquier tarea downstream.

Su relevancia no reside en capacidades linguisticas, sino en la reproducibilidad del proceso: el autor documenta que la perdida final de una ejecucion ininterrumpida y la de una ejecucion interrumpida tras el paso 3 y reanudada coinciden exactamente (`6.114025115966797`), con hashes SHA-256 identicos del estado final. Esto convierte al checkpoint en evidencia verificable de que el mecanismo de checkpoint-recovery in-process funciona, aunque el propio autor aclara que no demuestra recuperacion ante reinicio de proceso, nodo o planificador.

El modelo emplea una arquitectura transformer decoder-only estilo Llama con 2 capas, hidden size 64, 4 cabezas de atencion y 2 cabezas key/value (GQA), contexto de 64 tokens y un vocabulario observado de 447 entradas. Los pesos se distribuyen en safetensors bajo licencia Apache-2.0, con el idioma portugues de Brasil como unico idioma declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (2 capas, GQA con 4 cabezas de atencion y 2 key/value) |
| Parametros totales | 149.696 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | portugues de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32), con configuracion y tokenizer incluidos |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con 2 capas, hidden size 64, 4 cabezas de atencion y 2 cabezas key/value, lo que implica atencion con query grouping (GQA). El vocabulario observado es de 447 tokens y la longitud de contexto es de 64 tokens. La inicializacion usa semilla 1701 y el tipo numerico es float32 en todo el checkpoint.

El entrenamiento consistio en seis pasos de optimizador sobre CPU, con una interrupcion simulada tras el paso 3, empleando ocho documentos sinteticos originales en portugues de Brasil del dataset `guicybercode/br-sovereign-llm-corpus`. El entorno registrado es PyTorch 2.13.0, Transformers 5.15.1, Tokenizers 0.22.2 y Python 3.13.12. No se aplicaron tecnicas de RLHF, DPO ni decodificacion especulativa; la innovacion tecnica documentada es la validacion de recuperacion exacta de estado: perdida inicial `6.131303787231445`, perdida final ininterrumpida y reanudada identicas (`6.114025115966797`), gradientes finitos y no nulos, pesos modificados, RNG de Python y PyTorch restaurados, y hash SHA-256 del estado final coincidente (`c68fc0da...6b4055`) en ambos recorridos.

## Capacidades

- Generacion de texto: tecnicamente puede ejecutar `generate`, pero el modelo esta inicializado aleatoriamente y entrenado solo seis pasos; su salida no es utilizable.
- Razonamiento, codigo y matematicas: no disponible; no se realizo ninguna evaluacion ni entrenamiento orientado a estas tareas.
- Tool calling / function calling: no soportado ni documentado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: limitadas al portugues de Brasil declarado, con vocabulario observado de 447 tokens.
- Capacidades especiales: ninguna; no hay modo thinking, vision ni audio.
- Inferencia alojada: deshabilitada en la model card (`inference: false`).

## Casos de uso

- Validacion de pipelines de entrenamiento desde cero: sirve como fixture para comprobar que un pipeline completo (tokenizacion, forward, backward, guardado y carga) se ejecuta sin errores antes de escalar a modelos mayores.
- Pruebas de checkpoint-recovery in-process: permite verificar que una interrupcion tras el paso 3 y su reanudacion producen un estado final con hash identico al de una ejecucion ininterrumpida.
- Test de integridad de artefactos: los hashes SHA-256 publicados (estado, manifiesto de checkpoint, informe de smoke test y tokenizer) permiten validar descargas y transformaciones de artefactos en CI.
- Pruebas de compatibilidad de versiones: util para comprobar que una combinacion concreta de PyTorch, Transformers y Tokenizers carga correctamente un checkpoint Llama en safetensors.
- Integracion continua de herramientas de serializacion: validar exportadores, conversores de formato y empaquetadores sin consumir recursos de GPU.
- Docencia y formacion interna: ejemplo minimo y reproducible de un ciclo de entrenamiento completo con metricas y hashes auditables.
- Validacion de rutas de carga en `AutoModelForCausalLM` y `AutoTokenizer`: comprobar que el codigo de carga funciona antes de apuntar a checkpoints reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que los valores de perdida son evidencia de validacion de ruta, no un resultado de calidad del modelo, y que no existe evaluacion de contaminacion, memorizacion ni seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (149.696 parametros, aproximadamente 0,6 MB de pesos); cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: ninguna en particular; el checkpoint se entreno y valido en CPU. Cualquier GPU con soporte CUDA, desde una GTX 1050 en adelante, es sobradamente suficiente.
- Cabe en GPU consumer: si, en todas; tambien en entornos sin GPU.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este checkpoint y su utilidad seria nula dado el tamano y la ausencia de entrenamiento real.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. No existen modelos comparables en la misma categoria, ya que este checkpoint es un fixture de pruebas de 149.696 parametros sin entrenamiento funcional, no un modelo de lenguaje destinado a inferencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje utilizable: inicializacion aleatoria y solo seis pasos de optimizador; el autor prohibe su uso para generacion, evaluacion, tareas downstream o conclusiones cientificas.
- Riesgo de memorizacion: con ocho documentos cortos de entrenamiento, debe asumirse posible la reproduccion de frases del fixture.
- Sin evaluacion de seguridad: no se ejecuto ninguna, por lo que no hay garantias sobre sesgos o contenido danino.
- Sin evaluacion de contaminacion: no hay resultados de benchmark-contamination para esta ejecucion de ingenieria.
- Alcance de la recuperacion: solo valida interrupcion y reanudacion in-process; no demuestra recuperacion ante reinicio de proceso, nodo o planificador.
- Contexto muy limitado: 64 tokens, insuficiente para cualquier caso de uso real.
- Vocabulario minimo: 447 tokens observados, lo que limita cualquier generacion coherente.
- Licencia: Apache-2.0 permite uso comercial del artefacto, pero el propio autor advierte que esta eleccion no preselecciona licencia para futuros pesos cientificos entrenados con otro corpus.
- Estado del optimizador no publicado: el estado interno `.pt` de recuperacion no esta incluido en el repositorio, por lo que no se puede reproducir el entrenamiento desde el checkpoint publicado.
- Inferencia alojada deshabilitada: no hay endpoint disponible en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guicybercode/br-sovereign-llm-smoke
- Dataset de entrenamiento: https://huggingface.co/datasets/guicybercode/br-sovereign-llm-corpus
- ORCID del autor: https://orcid.org/0009-0008-5294-224X
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
