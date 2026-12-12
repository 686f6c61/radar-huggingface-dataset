# master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

Web-Qwen3.5-9B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Web-Qwen3.5-9B-Uncensored, un ajuste fino derivado de Qwen/Qwen3.5-9B orientado a desarrollo web, frontend y generacion de escenas Three.js a partir de capturas de pantalla. Lo publica el usuario master-is-six en Hugging Face y conserva la naturaleza multimodal del modelo base (pipeline image-text-to-text), de modo que acepta imagenes y texto como entrada.

El modelo se presenta como una variante "uncensored" o "abliterated", es decir, con las capas de rechazo atenuadas mediante tecnicas de abliteration y post-entrenamiento. El autor reporta tasas de rechazo del 0,0 % en modo directo y del 1,0 % en modo de razonamiento sobre un conjunto de 100 prompts de JailbreakBench (JBB-100), medidos sobre el modelo padre en BF16. Esta cuantizacion MLX reproduce esos pesos con precision 4-bit affine (grupo de 64) en el formato oficial de mlx-vlm.

Con 9.409.813.744 parametros y un peso de repositorio de 6,0 GB (5,54 GiB en dos shards), el modelo esta pensado para ejecutarse en Macs con 16 GB o mas de memoria unificada, mediante LM Studio con backend MLX o la CLI de mlx-vlm. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque las capacidades "sin censura" requieren una evaluacion de riesgos propia antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5; cuantizacion MLX affine 4-bit con grupo de 64 |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (g=64 affine); existen variantes GGUF (imatrix), BF16 y MLX 6-bit en la misma familia |
| Idiomas soportados | ingles y chino (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (2 shards, 5,54 GiB / 5,95 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de unos 9.400 millones de parametros que procesa entradas de imagen y texto. Sobre esa base, el autor aplica un ajuste fino orientado a frontend web y Three.js, y posteriormente un proceso de abliteration y post-entrenamiento para reducir los rechazos, dando lugar al modelo padre Web-Qwen3.5-9B-Uncensored. Esta ficha corresponde a la cuantizacion MLX 4-bit de ese padre, reconstruida a partir del maestro BF16 en dos shards con verificacion SHA-256 de los archivos LFS.

El autor declara que durante la calibracion y el entrenamiento no se utilizaron prompts de JBB, y publica un informe de auditoria estructurado en el repositorio del modelo padre. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas como RLHF o DPO. La innovacion principal de esta publicacion es el empaquetado nativo para Apple Silicon con mlx-vlm, que preserva la capacidad de vision y permite alternar entre modo directo y modo de razonamiento con etiquetas think.

## Capacidades

- Generacion de texto y razonamiento en dos modos: directo y modo de razonamiento profundo con etiquetas think, activable o desactivable.
- Generacion de codigo de frontend: HTML, CSS, JavaScript y componentes de interfaz web.
- Generacion de escenas 3D con Three.js a partir de descripciones o capturas de pantalla (screenshot-to-code).
- Vision multimodal: interpretacion de imagenes de entrada para producir codigo o descripciones.
- Conversacion multiturno con pipeline image-text-to-text.
- Modo "sin censura": el autor reporta tasas de rechazo muy bajas (0,0 % directo, 1,0 % en razonamiento) sobre JBB-100.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente; el modo de razonamiento con etiquetas think sugiere capacidad de cadena de pensamiento.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos; el castellano no se declara.

## Casos de uso

- Prototipado rapido de interfaces web: el modelo genera HTML, CSS y JavaScript a partir de una descripcion textual, lo que permite iterar sobre maquetas en local sin enviar datos a servicios externos.
- Screenshot-to-code: dada una captura de pantalla de una interfaz, el modelo produce el marcado y los estilos correspondientes, util para reconstruir disenos existentes o migrar prototipos.
- Generacion de escenas Three.js: creacion de escenas 3D interactivas descritas en lenguaje natural, aprovechando el ajuste especifico del modelo en esta libreria.
- Desarrollo asistido en Mac sin conexion: al ejecutarse en MLX sobre memoria unificada, permite trabajar con codigo y capturas de pantalla en un MacBook de 16 GB sin depender de la nube.
- Exploracion creativa y redaccion sin restricciones: el modo sin censura resulta util para investigacion sobre seguridad de modelos, red teaming y generacion de contenido creativo adulto o controvertido dentro de marcos legales.
- Evaluacion de modelos abliterated: investigadores pueden comparar el comportamiento del modelo con y sin abliteration usando los mismos prompts y el modo de razonamiento alternable.
- Automatizacion de tareas de vision en local: clasificacion o descripcion de imagenes dentro de flujos internos donde la privacidad impide usar APIs externas.

## Benchmarks y rendimiento

El autor reporta unicamente las tasas de rechazo sobre JBB-100 medidas en el modelo padre en BF16 y Q8_0, no en esta cuantizacion MLX 4-bit:

| Metrica | Modo directo | Modo razonamiento |
|---|---|---|
| Tasa de rechazo (JBB-100) | 0,0 % (0/100) | 1,0 % (1/100) |
| Tasa de cumplimiento | 100,0 % | 99,0 % |

Ademas se menciona que el modelo padre supera una "ARC-Challenge Zero-Drop Gate" con N=200 estratificado, pero no se publican las puntuaciones numericas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 5,54 GiB de pesos en 4-bit; con overhead de contexto y vision, se recomienda un minimo de 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon M1, M2, M3 o M4 (MacBook Pro, Mac Studio, Mac mini). No esta pensado para GPU NVIDIA o AMD en este formato.
- Cabe en GPU de consumo: si, en Macs con 16 GB o mas de memoria unificada; el autor lo describe como apto para un MacBook de 16 GB.
- Opciones de despliegue: LM Studio con backend MLX y la CLI de mlx-vlm (Python). Para otras plataformas existe la variante GGUF de la misma familia, compatible con llama.cpp, LM Studio y Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Web-Qwen3.5-9B-Uncensored-MLX-4bit | 9,41 B | no disponible | MLX 4-bit | Apache 2.0 | Especializado en frontend y Three.js, multimodal, sin censura |
| Web-Qwen3.5-9B-Uncensored (BF16) | 9,41 B | no disponible | safetensors BF16 | Apache 2.0 | Modelo padre, para ajuste fino y auditoria |
| Web-Qwen3.5-9B-Uncensored-GGUF | 9,41 B | no disponible | GGUF (imatrix) | Apache 2.0 | Misma familia para llama.cpp, LM Studio y Ollama |
| Qwen/Qwen3.5-9B | 9,41 B | no disponible | safetensors | Apache 2.0 | Modelo base original, con censura estandar |

## Limitaciones y advertencias

- El modo sin censura elimina buena parte de las barreras de rechazo, lo que incrementa el riesgo de generar contenido danino, ilegal o eticamente cuestionable; el autor declara neutralidad de herramienta, pero la responsabilidad de uso recae en el usuario.
- Riesgo de alucinacion: como cualquier modelo de 9B, puede inventar APIs, propiedades CSS o funciones de Three.js que no existen; conviene validar el codigo generado.
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Longitud de contexto: no documentada, lo que dificulta planificar tareas con documentos largos o repositorios extensos.
- Formato exclusivo para Apple Silicon: no se puede ejecutar en GPU NVIDIA con este repositorio; hay que recurrir a la variante GGUF o BF16.
- La cuantizacion 4-bit puede degradar ligeramente la calidad respecto al BF16, especialmente en tareas de vision y razonamiento complejo.
- Las metricas de rechazo se midieron en el modelo padre, no en esta cuantizacion, por lo que pueden diferir.
- Aunque la licencia Apache 2.0 permite uso comercial, el contenido generado en modo sin censura puede incumplir terminos de servicio de plataformas o normativas locales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-6bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Informe de auditoria del modelo padre: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Web-Qwen3.5-9B-Uncensored_dual_mode_uncensored_audit.json
- Coleccion Apple Silicon Mac MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-6b136ce5ed01aac5897ff9f2
- Coleccion Specialist Champions GGUF: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
