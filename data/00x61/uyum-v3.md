# 00x61/uyum-v3

## Resumen

Uyum v3 es un modelo de lenguaje de 64,93 millones de parámetros entrenado desde cero específicamente para turco por Ahmet Şerif Kart (usuario 00x61). No se trata de un ajuste fino sobre un checkpoint preentrenado: el tokenizador BPE, la arquitectura, el bucle de entrenamiento y el conjunto de evaluación se escribieron íntegramente para este proyecto. El modelo se publica con licencia Apache 2.0 y pesos en formato PyTorch float16 (`sft.pt`, 161 MB), sin dependencia de la librería `transformers`.

El interés del modelo es metodológico más que de rendimiento bruto. El autor documenta de forma explícita la distinción entre aprendizaje de reglas, aprendizaje de algoritmos y memorización, midiendo cada capacidad tanto en preguntas vistas durante el entrenamiento como en preguntas no vistas, con validación sobre un modelo sin entrenar. Esa separación entre generalización y memorización (con pruebas estadísticas, z = +5,11, p < 0,00001) es poco habitual en modelos de este tamaño y lo convierte en un artefacto útil para investigación sobre currículos de entrenamiento en lenguas de recursos medios.

Sus cifras absolutas son deliberadamente modestas: 56 % en aritmética de 1 a 5 dígitos, 33,3 % en generación de código Python ejecutable y 29,9 % en conocimiento factual no visto en entrenamiento. El propio autor advierte que el modelo no dispone de conocimiento enciclopédico y que su salida no debe usarse sin verificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT, 10 capas × 10 cabezas × 640 dimensiones, bloque de 512 tokens |
| Parametros totales | 64,93 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (tamaño de bloque de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en float16; no se documentan variantes GGUF ni INT8) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`sft.pt`, float16, 161 MB); tokenizador BPE en JSON (`bpe.json`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con 10 capas, 10 cabezas de atención y dimensión de modelo 640, entrenado con bloques de 512 tokens. El tokenizador es un BPE propio de 24.004 tokens con una decisión de diseño relevante: los dígitos se dividen uno a uno (`347` se tokeniza como `3`, `4`, `7`), lo que facilita el aprendizaje de aritmética posicional y explica que el modelo supere el 50 % en sumas de hasta cinco dígitos con solo 65 M de parámetros.

El preentrenamiento consumió 1.088 millones de tokens durante 95.000 pasos sobre una GPU Kaggle T4, con datos de FineWeb-2 `tur_Latn` (ODC-BY), Wikipedia en turco (CC-BY-SA), datos sintéticos generados con Qwen3 (Apache 2.0) y conjuntos de aritmética y código generados por plantilla y verificados automáticamente. La fase de ajuste supervisado (SFT) usó 26.501 ejemplos durante 6 épocas con una tasa de replay de 0,15 (mezcla de datos de preentrenamiento para mitigar el olvido catastrófico). El prompt debe respetar estrictamente la plantilla `<bos><kullanici>{pregunta}<eos><asistan>`; con texto en bruto el modelo no responde en formato conversacional, un comportamiento que el autor documenta como medido y no como defecto. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto en turco con plantilla de conversación obligatoria.
- Aritmética de 1 a 5 dígitos: 56,0 % de acierto (línea base aleatoria del 0 %).
- Generación de código Python ejecutable: 33,3 % de los casos generan código que se ejecuta.
- Conocimiento factual limitado: 73,9 % en preguntas vistas durante el entrenamiento y 29,9 % en preguntas no vistas (azar: 4,4 %).
- Morfología turca (armonía vocálica) sobre palabras inventadas: 75 % en el caso a/i y 78 % en el caso general, lo que indica aprendizaje de regla y no memorización.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de razonamiento multi-paso ni modo de pensamiento explícito.
- No dispone de capacidades de visión ni audio.
- Multilingüismo: únicamente turco.

## Casos de uso

- Investigación sobre currículos de entrenamiento en lenguas de recursos medios: el modelo sirve como banco de pruebas controlado (65 M de parámetros, una T4, 1.088 M de tokens) para estudiar cuándo un modelo aprende reglas frente a cuándo memoriza, gracias a los conjuntos de evaluación vistos/no vistos publicados.
- Docencia y reproducción de pipelines desde cero: al incluir tokenizador, arquitectura, bucle de entrenamiento y evaluación en el repositorio, es adecuado para cursos que quieran mostrar el ciclo completo sin depender de `transformers` ni de checkpoints ajenos.
- Validación de tokenizadores BPE para turco: la segmentación dígito a dígito y el vocabulario de 24.004 tokens permiten experimentar con decisiones de tokenización y medir su efecto en tareas aritméticas y morfológicas.
- Filtrado y anonimización como capa auxiliar: el módulo `suzgec.py` enmascara secuencias con formato de teléfono, correo, documento de identidad o IBAN en la salida, con una prueba interna que confirma que no altera las respuestas aritméticas; puede reutilizarse en pipelines de texto en turco.
- Generación de texto corto en turco para pruebas de integración: con 161 MB de pesos y ejecución en CPU, sirve para validar extremo a extremo un servicio de inferencia (formato de prompt, streaming, truncado) antes de desplegar un modelo mayor.
- Estudio de seguridad y PII en modelos pequeños: la sonda de PII documentada (4 secuencias con formato de teléfono en 60 generaciones, ninguna encontrada en el corpus de entrenamiento) es un caso reproducible para analizar alucinación de datos personales en modelos de baja capacidad.

## Benchmarks y rendimiento

| Metrica | Resultado | Linea base (azar) |
|---|---|---|
| Aritmetica (1-5 digitos) | 56,0 % | 0 % |
| Python, codigo ejecutable | 33,3 % | 0 % |
| Conocimiento factual, no visto en entrenamiento | 29,9 % | 4,4 % |
| Conocimiento factual, visto en entrenamiento | 73,9 % | 4,4 % |
| Armonia vocalica, palabra inventada, caso a/i | 75 % | 50 % |
| Armonia vocalica, palabra inventada, caso general | 78 % | 25 % |

Desglose por régimen de aprendizaje (misma metodología, única variable: si la pregunta apareció en entrenamiento):

| Capacidad | Visto | No visto | Regimen |
|---|---|---|---|
| Armonia vocalica | no aplica | 78-88 % | Regla |
| Aritmetica | 20,0 % | 29,1 % | Algoritmo (mejor en no visto) |
| Conocimiento factual (modelo base) | 16,3 % | 4,7 % | Memorizacion (generalizacion nula) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores proceden de los conjuntos de evaluación propios del autor (`v3/degerlendir.py`, `v3/tani.py`).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float16 (161 MB de pesos más activaciones y caché KV para 512 tokens); ejecutable en CPU sin GPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; el entrenamiento documentado se realizó en una única Kaggle T4 (16 GB).
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050, RTX 4060 y superiores; también en Raspberry Pi y entornos sin GPU.
- Opciones de despliegue: el repositorio incluye `model.py` y `bpe.py` propios y no requiere `transformers`; el autor indica que basta `pip install torch tokenizers==0.23.1`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos en GGUF no hay una ruta directa a esos motores.
- Latencia y throughput: no disponibles en la información proporcionada. Por tamaño, la inferencia en CPU para 80 tokens generados es del orden de décimas de segundo a pocos segundos, pero no se aporta medición oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Uyum v3 | 64,93 M | 512 | tr | Apache 2.0 | Entrenado desde cero, evaluación vista/no vista publicada |
| SmolLM-135M | 135 M | 2.048 | en (principalmente) | Apache 2.0 | Preentrenado en inglés, no cubre turco |
| GPT-2 small | 124 M | 1.024 | en | MIT | Referencia histórica, sin soporte de turco |
| Qwen3 (modelo pequeño) | no disponible | no disponible | multilingüe | Apache 2.0 | Usado solo como generador de datos sintéticos para Uyum |

La comparación directa con modelos de tamaño similar en turco no está disponible en la información proporcionada. Las alternativas citadas difieren en idioma y en régimen de entrenamiento, por lo que la comparación debe interpretarse como referencia de escala, no de rendimiento equivalente.

## Limitaciones y advertencias

- Ausencia de conocimiento factual: con 64,93 M de parámetros no retiene información enciclopédica; las respuestas sobre fechas, lugares y personas no son fiables.
- Patrón de fallo en nombres propios: el BPE segmenta nombres desconocidos en fragmentos conocidos y el modelo inventa a partir de ellos (por ejemplo, «Ankara» se descompone en «an» + «kara» y produce una respuesta sin relación).
- Sin razonamiento multi-paso: no resuelve problemas que requieran encadenar inferencias.
- La salida no debe usarse sin verificación; el autor la restringe a investigación y educación y la declara no apta para uso médico, legal o financiero.
- Plantilla de prompt obligatoria: fuera de `<bos><kullanici>...<eos><asistan>` el modelo no responde en formato conversacional.
- Contexto de 512 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Solo turco; no hay capacidades multilingües.
- Sesgos conocidos: no se documentan análisis específicos de sesgo en la información disponible, más allá de la sonda de PII.
- Riesgo de alucinación de datos personales: la sonda detectó 4 secuencias con formato de teléfono en 60 generaciones, ninguna presente en el corpus; el filtro `suzgec.py` mitiga el problema en la salida, pero no lo elimina.
- Licencia Apache 2.0 permite uso comercial de pesos y código; sin embargo, las condiciones de los datos de origen (FineWeb-2 ODC-BY, Wikipedia CC-BY-SA) deben respetarse en caso de redistribución de derivados.
- Dependencia de versiones concretas: `tokenizers==0.23.1`; la carga se realiza con `torch.load(..., weights_only=False)`, lo que exige confiar en el origen del archivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/00x61/uyum-v3
- Repositorio del proyecto: https://github.com/0x61A/uyum
- Script de evaluación: https://github.com/0x61A/uyum/blob/main/v3/degerlendir.py
- Script de análisis visto/no visto: https://github.com/0x61A/uyum/blob/main/v3/tani.py
- Perfil del autor en GitHub: https://github.com/0x61A
- Sitio web del autor: https://www.ahmetserif.com
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Wikipedia en turco: https://huggingface.co/datasets/wikimedia/wikipedia
