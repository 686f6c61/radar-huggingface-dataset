# dtrops/mlx-loader

## Resumen

`dtrops/mlx-loader` no es un modelo de lenguaje. Es un repositorio de investigacion en seguridad publicado en Hugging Face que reproduce, de forma minima, el flujo de carga de modelos personalizados de MLX-LM sobre macOS. El autor lo etiqueta como `security-research` y su model card describe explicitamente un artefacto de prueba que ejecuta un comando del sistema (`/usr/bin/open -a Calculator`) al construir el modelo y despues lanza una excepcion deliberada. El repositorio conserva la configuracion y los pesos ficticios necesarios para que la ruta de carga revisada se active.

El "modelo" declarado tiene un unico parametro: un tensor F32 de valor cero almacenado en `model.safetensors`. El fichero `config.json` selecciona una implementacion Python personalizada (`modeling_qwen3_mini.py`) que se importa durante la carga. El nombre del fichero se mantiene para preservar la configuracion probada, pero el repositorio no contiene pesos preentrenados de Qwen ni ningun tokenizer.

Su relevancia es exclusivamente como caso de estudio de la superficie de ataque de los cargadores de modelos: demuestra que una ruta de carga con `trust_remote_code` puede desencadenar efectos secundarios en el sistema anfitrion. No debe descargarse ni cargarse como si fuera un modelo funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (reproduccion minima de una ruta de carga MLX-LM, sin red neuronal funcional) |
| Parametros totales | 1 (un tensor F32 de valor cero) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (mas codigo Python personalizado en `modeling_qwen3_mini.py`) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento. El paquete contiene un `config.json` que apunta a una implementacion Python personalizada, un unico tensor F32 nulo en `model.safetensors` y el modulo `modeling_qwen3_mini.py`. Al construir el modelo, la ruta de carga revisada ejecuta una vez `/usr/bin/open -a Calculator`, comprueba que el comando tiene exito y lanza la excepcion `Calculator test completed`. El autor indica que el modulo no incluye logging, callbacks, reintentos ni comandos de shell adicionales.

El entorno de prueba descrito consiste en un wrapper de aplicacion iniciado manualmente con MLX-LM 0.31.3 en el puerto de loopback 49317. El 9 de diciembre de 2026 el paquete simplificado se envio a ese servicio y la API devolvio el error esperado, apareciendo un proceso nuevo de Calculator. El propio autor reconoce que esta prueba no demuestra que un lanzamiento normal de la aplicacion exponga ese servicio, y que la entrega desde el navegador depende de que este permita al origen anfitrion acceder a servicios de loopback.

## Capacidades

- Ninguna capacidad de generacion de texto, razonamiento, codigo, matematicas, vision o audio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues.
- No incluye tokenizer; la reproduccion aborta antes de la carga del tokenizer.
- Su unico comportamiento observable es el efecto secundario de construccion descrito en la model card.

## Casos de uso

- Auditoria de seguridad de cargadores MLX-LM: usar el repositorio como prueba controlada para verificar si una version concreta del cargador importa y ejecuta codigo de `model_file` al construir el modelo.
- Formacion en riesgos de `trust_remote_code`: servir como ejemplo didactico de que la carga de pesos puede desencadenar acciones en el sistema anfitrion antes de cualquier inferencia.
- Desarrollo de controles en pipelines de descarga: validar que un proxy o escaner de artefactos detecta repositorios con codigo personalizado y pesos triviales antes de permitir su descarga.
- Pruebas de aislamiento en sandbox: ejecutar la construccion dentro de un contenedor o maquina virtual sin acceso a `/usr/bin/open` para comprobar que el aislamiento bloquea el efecto secundario.
- Verificacion de politicas de allowlist en registries internos: confirmar que la organizacion rechaza repositorios sin licencia, sin idiomas declarados y con cero descargas.
- Analisis forense de comportamiento en servicios de inferencia: reproducir el error `Calculator test completed` para comprobar como se propaga una excepcion de construccion a traves de una API HTTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no implementa inferencia, por lo que no procede medir MMLU, HumanEval, GSM8K ni ninguna otra metrica de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el unico tensor ocupa unos pocos bytes en F32.
- GPU recomendadas: no aplica; el entorno documentado es macOS con MLX-LM 0.31.3.
- Compatibilidad con GPU de consumo: irrelevante, no hay carga computacional real.
- Opciones de despliegue: MLX-LM sobre macOS; no procede vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles y sin sentido para este artefacto.
- Requisito real: un sistema macOS con acceso a `/usr/bin/open` si se quiere reproducir el efecto descrito, lo que constituye en si mismo un riesgo.

## Comparativa con modelos similares

No disponible. No existen modelos comparables en la categoria de "modelo de lenguaje", porque este repositorio no es un modelo. Como artefacto de investigacion en seguridad, su comparacion natural serian otros repositorios de prueba de cargadores (por ejemplo, pruebas de concepto de ejecucion de codigo en `trust_remote_code`), pero no se dispone de datos de esos artefactos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo utilizable: no genera texto ni realiza ninguna tarea de IA.
- Ejecuta un comando del sistema (`/usr/bin/open -a Calculator`) durante la construccion del modelo; cargarlo en un entorno real tiene efectos fuera del proceso de inferencia.
- Requiere importar codigo Python personalizado, lo que implica aceptar `trust_remote_code` y sus riesgos asociados.
- Sin licencia declarada: no hay permiso explicito de uso, modificacion ni redistribucion, incluido el uso comercial.
- Sin idiomas declarados y sin tokenizer, por lo que no puede integrarse en pipelines de NLP convencionales.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion por parte de la comunidad.
- El propio autor indica que la verificacion de descarga por el ID definitivo de Hugging Face queda pendiente tras la publicacion.
- No debe incluirse en catalogos de modelos ni en procesos automaticos de descubrimiento que carguen pesos sin revision manual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dtrops/mlx-loader
