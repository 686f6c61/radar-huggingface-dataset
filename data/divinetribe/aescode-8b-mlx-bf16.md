# divinetribe/AesCode-8B-MLX-bf16

## Resumen

AesCode-8B-MLX-bf16 es la conversion a MLX en precision completa (bf16) de AesCode-8B, un modelo vision-language de Microsoft disenado para generar artefactos visuales ricos en informacion (presentaciones, posters, dashboards, informes) como HTML/CSS estructurado, editable y verificable. Partiendo de Qwen3-VL-8B-Instruct, el modelo lee disenos o capturas de pantalla y escribe de vuelta el codigo HTML/CSS correspondiente, manteniendo intacta la torre de vision para que la inferencia se ejecute de forma nativa en Apple Silicon.

El repositorio lo publica el usuario divinetribe como conversion de pesos sin cuantizar (750 tensores, 17,5 GB, cuatro shards), pensada para la libreria mlx-vlm. Existen tambien variantes de 8 bits (para equipos de 16 GB) y de 4 bits (para equipos de 8 GB) que pasaron la misma verificacion de vision.

Su relevancia actual radica en que combina generacion de codigo estetico y multimodalidad en un unico modelo de 8,8B parametros, con resultados declarados en el paper de AesCode que superan en su tabla comparativa a modelos propietarios de referencia en la tarea de generacion de infografias. La licencia Apache-2.0 facilita su adopcion comercial y academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration: torre de vision qwen3_vl + decodificador de texto qwen3_vl_text |
| Parametros totales | 8.767.123.696 (8,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta conversion); 8 bits y 4 bits en repositorios hermanos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, bf16, 750 tensores, 17,5 GB, 4 shards) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL: un transformer que combina una torre de vision (`qwen3_vl`) con un decodificador de texto (`qwen3_vl_text`), lo que permite procesar simultaneamente imagenes y texto (pipeline image-text-to-text). Segun la model card, AesCode parte de Qwen3-VL-8B-Instruct y se entrena con cold-start SFT seguido de GDPO (una variante de optimizacion por preferencias guiada por recompensas) sobre siete canales de recompensa.

La innovacion tecnica declarada consiste en separar los requisitos semanticos de las senales visuales mediante supervision estructurada en grafo y recompensas desacopladas entre modalidades. El resultado es un modelo capaz de generar HTML/CSS con estructura semantica verificable y calidad visual cuidado, no solo texto plausible. Esta conversion concreta no modifica el entrenamiento: solo repaqueta los pesos originales a bf16 MLX, manteniendo la torre de vision.

## Capacidades

- Generacion de artefactos visuales ricos (slides, posters, dashboards, informes) como HTML/CSS estructurado y editable.
- Comprension de imagenes: lectura de disenos, capturas de pantalla y fotogramas de video; generacion de alt-text y descripcion visual.
- Generacion de codigo asociada a la imagen de entrada (image-text-to-text).
- Funcionamiento en modo solo texto (`num_images=0`, sin argumento `image=`).
- Verificacion cualitativa de contenido visual (la model card muestra un caso real de QC de pose en fotogramas de videojuego).
- Conversacion multi-turno (tag `conversational`).
- Refuerzo por aprendizaje por refuerzo (tags `reinforcement-learning`) que afecta al estilo de la salida generada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Conversion de capturas de pantalla a HTML/CSS: a partir de una imagen de diseno, el modelo genera un archivo HTML unico con estilos, util para prototipado rapido y rediseno de interfaces.
- Generacion de informes y dashboards visuales: produce HTML/CSS con graficos, tablas y estilos listos para incrustar en portales internos o correos, con estructura semantica verificable.
- Automatizacion de alt-text accesible: dado un diseno o fotograma, devuelve descripciones textuales que cumplen requisitos de accesibilidad web.
- Control de calidad visual en produccion: el ejemplo de la model card muestra su uso para verificar si una pose es anatomicamente plausible en fotogramas de videojuegos, un patron aplicable a control de calidad de contenido grafico.
- Prototipado de presentaciones y posters: el modelo traduce prompts descriptivos en HTML/CSS con jerarquia tipografica y layout cuidado para equipos de marketing o diseno.
- Asistente local de desarrollo en Apple Silicon: al ejecutarse con mlx-vlm, puede integrarse en un IDE o flujo de desarrollo en macOS sin depender de la nube, generando fragmentos de HTML/CSS a partir de imagenes o descripciones.
- Extraccion de estructura de interfaces para pipelines de migracion: leyendo capturas legadas, el modelo reconstruye markup que puede servir de base para reescribir pantallas en frameworks modernos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| AesCode paper (300 prompts de infografia, 3 generaciones, sin seleccion) | Overall | 82,94 |
| AesCode paper | Rule | 90,07 |
| AesCode paper | Visual (mejora sobre Qwen3-VL-8B de referencia) | +31,1 puntos |
| Comparativa en tabla del paper: GPT-5.5 (reference-conditioned) | Overall | 81,28 |
| Comparativa en tabla del paper: Claude Opus 4.8 | Overall | 80,39 |

Los numeros provienen del paper de AesCode y de la model card; las filas de comparacion corresponden a la misma tabla del paper con prompts condicionados por referencia. No hay resultados de MMLU, HumanEval o GSM8K en la informacion proporcionada.

## Requisitos de hardware

- VRAM/espacio en disco para esta variante bf16: 17,5 GB; la model card indica que las variantes 8-bit (aproximadamente la mitad) y 4-bit (la mas pequena) estan pensadas para equipos de 16 GB y 8 GB respectivamente.
- Orientada a Apple Silicon: el repositorio usa mlx-vlm y pesos MLX, por lo que la ejecucion nativa es en chips de Apple (M1/M2/M3/M4 con memoria unificada suficiente).
- GPU NVIDIA (A100, H100, RTX 4090): no disponible en la informacion proporcionada; los formatos publicados son MLX, no GGUF cuantizado.
- Opciones de despliegue: mlx-vlm (libreria declarada). No se mencionan llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Overall AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-8B-MLX-bf16 (esta conversion) | 8,8B | no disponible | 82,94 (Rule 90,07) | apache-2.0 | MLX bf16; 8-bit y 4-bit en repos hermanos |
| Qwen3-VL-8B-Instruct (base) | ~8B | no disponible | linea base; AesCode informa +31,1 puntos Visual | no disponible | Hugging Face |
| GPT-5.5 (reference-conditioned, tabla del paper) | no disponible | no disponible | 81,28 | propietaria | API |
| Claude Opus 4.8 (tabla del paper) | no disponible | no disponible | 80,39 | propietaria | API |

La comparativa se limita a las filas reportadas en el paper de AesCode. No hay datos de contexto ni de otros benchmarks para completar la tabla.

## Limitaciones y advertencias

- Es una conversion de pesos, no un modelo nuevo: toda la calidad y los sesgos provienen del AesCode-8B original y, en ultima instancia, de Qwen3-VL-8B-Instruct.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar contenido en el HTML/CSS o describir elementos visuales ausentes; la model card muestra un caso donde el modelo ubica mal las manos (en la cintura en vez de en posicion de guardia), ilustrando que las lecturas visuales pueden ser imperfectas.
- Idiomas soportados no declarados en la informacion proporcionada; el rendimiento fuera del ingles o del chino no esta documentado.
- Requisitos de hardware especificos de Apple Silicon: la variante bf16 no esta en formato GGUF ni cuantizada para GPU NVIDIA, lo que limita su despliegue fuera de macOS/MLX.
- No hay datos de contexto maximo documentados, lo que impide planificar conversaciones o documentos largos con garantias.
- Soporte de tool calling, agentes y capacidades multilingues no verificado en la documentacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar los terminos de Qwen3-VL-8B-Instruct y del checkpoint microsoft/AesCode-8B como cadenas de licencia heredadas.
- El repositorio es una conversion de terceros (divinetribe), no oficial de Microsoft; la model card original debe consultarse para detalles de entrenamiento y evaluacion.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/divinetribe/AesCode-8B-MLX-bf16
- Variante 8 bits: https://huggingface.co/divinetribe/AesCode-8B-MLX-8bit
- Variante 4 bits: https://huggingface.co/divinetribe/AesCode-8B-MLX-4bit
- Checkpoint original de Microsoft: https://huggingface.co/microsoft/AesCode-8B
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper AesCode: https://arxiv.org/abs/2610.18860
- Pagina del proyecto AesCode: https://microsoft.github.io/AesCode/
- Codigo de AesCode: https://github.com/microsoft/AesCode
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
