# Lucasgitguy-co/wiki-model-tiny-GGUF

## Resumen

wiki-model-tiny-GGUF es la version cuantizada en formato GGUF del modelo Lucasgitguy-co/wiki-model-tiny, un transformer de 12,5 millones de parametros entrenado desde cero por el desarrollador Lucasgitguy-co. Su proposito es muy concreto: responder preguntas factuales breves sobre temas de Wikipedia y corregir afirmaciones erroneas, siempre que se le proporcione un contexto de apoyo. No es un modelo de proposito general, sino una herramienta especializada de generacion de texto condicionada por contexto.

El modelo emplea una arquitectura transformer de tipo llama con una anchura de 320 dimensiones (dato deducido de la nota sobre cuantizacion: la anchura no es multiplo de 256, lo que impide generar K-quants) y una ventana de contexto de solo 384 tokens. Se distribuye en dos variantes GGUF, F16 y Q8_0, y esta pensado para ejecutarse en llama.cpp como un modelo `llama` convencional. Su licencia Apache-2.0 facilita su uso comercial, aunque los datos de entrenamiento derivados de Wikipedia estan bajo CC BY-SA 4.0.

Su relevancia actual es limitada pero ilustrativa: demuestra el flujo completo de entrenamiento desde cero, conversion a GGUF y validacion de equivalencia numerica respecto al modelo original en PyTorch. Es un caso de estudio util para quienes quieran entender la cadena de herramientas de llama.cpp con modelos diminutos, mas que un modelo para produccion real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (anchura 320, RoPE en layout intercalado de llama.cpp) |
| Parametros totales | 12.539.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | F16 y Q8_0 (sin K-quants: la anchura 320 no es multiplo de 256) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (F16 y Q8_0) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con pesos fusionados `qkv` y `gate_up`, que el script `convert_tiny.py` separa durante la conversion a GGUF. Utiliza RoPE con el layout intercalado propio de llama.cpp, por lo que no requiere reordenacion de pesos. El tokenizador es un BPE a nivel de byte almacenado como `gpt2` con el pre-tokenizer `gpt-2`, lo que garantiza compatibilidad con llama.cpp.

El entrenamiento se realizo desde cero en PyTorch sobre datos derivados de Wikipedia (CC BY-SA 4.0). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card remite a la carpeta `training/` del repositorio para detalles sobre el entrenamiento y el fine-tuning, y a `calibration/README.md` para la calibracion aplicable. La validacion reportada indica que los ids de tokens coinciden con el tokenizador original en los tres formatos de prompt y que la salida greedy (F32 y F16) es identica al modelo PyTorch en 4 prompts hasta el token de fin de respuesta; Q8_0 se verifico en un unico prompt.

## Capacidades

- Generacion de texto factual breve condicionada por contexto, mediante etiquetas de prompt `<fact>`, `<q>`, `<fix>` y `<ctx>`.
- Respuesta a preguntas sobre temas de Wikipedia cuando se le proporciona contexto explicito.
- Correccion de afirmaciones erroneas mediante la etiqueta `<fix>`.
- Generacion de texto en ingles unicamente.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- No incluye el indice BM25 del paquete Python original, por lo que el contexto debe aportarse manualmente.

## Casos de uso

- Respuesta a preguntas factuales con contexto controlado: dado un fragmento de Wikipedia en `<ctx>`, el modelo responde a una pregunta en `<q>` usando solo esa informacion, lo que lo hace adecuado para prototipos de QA extractivo de bajo coste.
- Correccion de afirmaciones en pipelines de verificacion: la etiqueta `<fix>` permite introducir una afirmacion y obtener una version corregida a partir del contexto, util para experimentos de fact-checking automatizado.
- Docencia y demostracion de llama.cpp: su tamano minimo (25 MB en F16, 14 MB en Q8_0) permite mostrar el flujo completo de descarga, ejecucion con `llama-completion` y validacion de equivalencia en cualquier maquina.
- Pruebas de integracion de tokenizadores y formatos GGUF: sirve como caso de test para verificar que un tokenizador BPE a nivel de byte se comporta igual en PyTorch y en llama.cpp.
- Experimentos de investigacion sobre modelos diminutos: permite estudiar el comportamiento de modelos de 12,5 M de parametros en tareas de recuperacion aumentada sin coste de infraestructura.
- Generacion de resumenes de una sola frase a partir de un contexto corto, limitado a los 384 tokens de ventana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en ambos formatos (F16 ocupa 0,025 GB y Q8_0 0,014 GB en disco).
- GPU recomendadas: cualquier GPU, incluida una iGPU; el modelo cabe en CPU sin problema.
- Cabe en cualquier GPU de consumo, incluso en tarjetas con 2 GB de VRAM o en modo CPU puro.
- Opciones de despliegue: llama.cpp (`llama-completion`), y por extension cualquier frontend compatible con GGUF (Ollama, llama-cpp-python), aunque la model card solo documenta llama.cpp.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo, la latencia sera de milisegundos en CPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| wiki-model-tiny-GGUF | 12,5 M | 384 | en | Apache-2.0 | GGUF |
| Modelos tiny de QA (p. ej. destilados de BERT) | variable | 512 | multilingue | variable | safetensors |
| Modelos de chat de 1B-3B (p. ej. Qwen, Llama) | 1.000-3.000 M | 8.000-32.000 | multilingue | variable | GGUF, safetensors |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Sin contexto, el modelo "mayoritariamente inventa" datos, segun reconoce la propia model card; el riesgo de alucinacion es alto en uso no condicionado.
- Ventana de contexto muy reducida (384 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- Solo soporta ingles; no hay capacidades multilingues.
- No incluye el indice BM25 del paquete Python original, por lo que la recuperacion de contexto debe implementarse aparte.
- No dispone de K-quants por incompatibilidad de la anchura (320 no es multiplo de 256); las opciones de cuantizacion se limitan a F16 y Q8_0.
- La licencia del modelo es Apache-2.0, pero los datos de entrenamiento derivados de Wikipedia estan bajo CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y comparticion en ciertos usos.
- No es adecuado para produccion generalista: su tamano y contexto lo limitan a prototipos, demostraciones y experimentos controlados.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Lucasgitguy-co/wiki-model-tiny-GGUF
- Modelo base: https://huggingface.co/Lucasgitguy-co/wiki-model-tiny
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
