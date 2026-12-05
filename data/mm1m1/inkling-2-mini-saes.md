# mm1m1/inkling-2-mini-saes

## Resumen

Inkling 2 Mini SAEs es una colección de autoencoders dispersos (sparse autoencoders, SAE) entrenados sobre las activaciones internas de seis capas del modelo Thinking Machines Inkling 2 Mini. No es un modelo generativo: es una herramienta de interpretabilidad mecanicista que permite descomponer los estados ocultos del modelo base en 32.768 características interpretables, de las cuales exactamente 32 están activas por token y pase. El autor es el usuario mm1m1, que publica este trabajo como vista previa temprana de un proyecto de investigación en curso.

La relevancia de esta publicación radica en que los SAE se han convertido en una de las técnicas dominantes para auditar y controlar modelos de lenguaje de gran escala. A diferencia de versiones anteriores centradas solo en lectura, estos SAE están diseñados para poder empalmarse en el modelo base y realizar experimentos de steering (dirección de activaciones) y ablación de características, lo que los convierte en una infraestructura útil tanto para investigadores como para equipos que necesiten depurar comportamientos o mitigar sesgos en producción.

El modelo base Inkling 2 Mini es un transformer híbrido con mezcla de expertos (MoE) de 24 capas, tamaño oculto 2304 y 128 expertos con 8 activos por token. Las capas 6 a 17 se ejecutan en bucle tres veces por token ("loop"), lo que introduce una complejidad adicional que los SAE manejan mediante un centrado específico por pase. Este repositorio cubre las capas 3, 8, 11, 14, 17 y 21, con distintos niveles de calidad según la capa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder TopK sobre activaciones de un transformer MoE con capas en bucle |
| Parametros totales | 32.768 características por capa; matriz de codificación 32768×2304 y de decodificación 2304×32768 por SAE (604 MB en float32 por archivo) |
| Parametros activos | 32 características activas por token y pase |
| Longitud de contexto | No disponible (depende del modelo base Inkling 2 Mini) |
| Tipos de cuantizacion | No disponible; pesos publicados en float32 |
| Idiomas soportados | No disponibles (heredados del modelo base, no especificados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

Cada SAE es un diccionario TopK con 32.768 características latentes sobre un espacio de 2304 dimensiones, correspondiente al tamaño oculto de Inkling 2 Mini. La codificación aplica un centrado por pase (restando la media de estado de la capa para ese pase concreto), un escalado por un factor `scale` y una proyección lineal seguida de una selección de las 32 activaciones mayores con ReLU. La decodificación invierte el proceso sumando de nuevo la media del pase. El centrado es obligatorio porque las capas 6 a 17 del modelo base se ejecutan tres veces por token y cada pase introduce un desplazamiento distinto (un "contador de bucle") que, sin corregir, consumiría capacidad del SAE.

El entrenamiento se realizó sobre estados de 40 millones de tokens para las capas 3 y 21 (esta última con un ajuste fino adicional por divergencia KL) y de 120 millones de tokens para las capas 8, 11, 14 y 17, con tres pases por token en las capas en bucle. Los datos de entrenamiento provienen de FineWeb-Edu y WildChat-1M. El repositorio incluye índices de características por capa con activaciones máximas, recuentos de disparo y las 30 ocurrencias principales sobre 256 documentos de test de FineWeb-Edu, además de un índice mayor sobre 100 millones de tokens que permite explicar y puntuar automáticamente casi todas las características.

## Capacidades

- Extracción de características interpretables de las capas 3, 8, 11, 14, 17 y 21 de Inkling 2 Mini.
- Lectura de activaciones por token y por pase, con 32 características activas exactas por token.
- Steering: modificación de la salida de una capa sumando o restando direcciones de características para inducir o suprimir comportamientos.
- Ablación de características: eliminación selectiva de activaciones para estudiar su contribución causal.
- Empalme directo en el modelo base mediante hooks de PyTorch en `model.model.language_model.layers[L]`.
- Soporte de análisis automático de interpretabilidad (auto-interp) gracias a los índices de características incluidos.
- Compatibilidad con el tokenizador y la revisión concreta del modelo base especificada en `config.json`.

## Casos de uso

- Auditoría de seguridad de modelos: identificar características asociadas a contenido dañino, sesgos o filtración de datos personales y aplicar ablación selectiva para reducir su activación en producción.
- Steering controlado en investigación: inyectar o suprimir direcciones semánticas concretas (por ejemplo, tono, estilo o dominio) sin reentrenar el modelo base, útil para experimentos de alineación.
- Depuración de comportamientos anómalos: localizar qué capas y características se activan ante respuestas incorrectas o alucinaciones, guiando ajustes de prompts o de fine-tuning.
- Análisis de la estructura de bucles del modelo base: estudiar cómo evolucionan las representaciones a lo largo de los tres pases de las capas 6 a 17, algo imposible con SAE de una sola pasada.
- Investigación en interpretabilidad mecanicista: servir como banco de pruebas reproducible para comparar métodos de SAE, TopK frente a otras variantes, y métricas de fidelidad.
- Educación y formación técnica: usar los índices de características y las activaciones de test para ilustrar en cursos cómo se descompone un transformer MoE en unidades semánticas.
- Evaluación de robustez ante ataques de prompt injection: monitorizar características concretas que se disparen ante instrucciones maliciosas y construir detectores basados en activaciones internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta únicamente métricas internas de fidelidad: la capa 14 no supera el umbral de fidelidad del autor, la capa 21 queda en el límite (por encima del umbral en 0,004 nats, menos de un error estándar) y el steering es débil en las capas 3, 17 y 21 (solo entre el 1 % y el 5 % de las características muestreadas responden).

## Requisitos de hardware

- VRAM para el SAE: cada archivo de SAE ocupa 604 MB en float32; cargar las seis capas más los índices de características requiere del orden de 4-6 GB adicionales a los del modelo base.
- El modelo base Inkling 2 Mini (24 capas, MoE de 128 expertos) es un modelo grande; en bfloat16 necesita una GPU de gama alta. Se recomienda A100 80 GB o H100 para inferencia cómoda con contexto largo.
- En GPUs de consumo (RTX 4090 24 GB) es probable que el modelo base no quepa completo; sería necesario cuantizarlo o usar offload, aunque la model card no especifica cuantizaciones oficiales.
- Despliegue del SAE: el código de ejemplo usa `transformers` 5.24.1 y `safetensors`; los tensores del SAE pueden mantenerse en CPU mientras el modelo base corre en GPU, ya que el hook devuelve las activaciones a CPU.
- Latencia y throughput: no disponibles; el coste del SAE es despreciable frente al forward del modelo base, pero el hook añade sincronización GPU-CPU por token y pase.
- Alternativas de despliegue del modelo base: vLLM o TGI para servido, llama.cpp/Ollama solo si existieran pesos GGUF (no publicados en este repositorio).

## Comparativa con modelos similares

| Modelo | Tipo | Caracteristicas | Capas cubiertas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mm1m1/inkling-2-mini-saes | SAE TopK sobre Inkling 2 Mini | 32.768 por capa, 32 activas | 6 de 24 | Apache 2.0 | Hugging Face |
| SAE de Anthropic (Gemma Scope y similares) | SAE sobre modelos Gemma | Decenas de miles por capa | Amplia cobertura | Apache 2.0 / Gemma | Hugging Face |
| SAE de OpenAI (publicaciones de interpretabilidad) | SAE sobre GPT-2 pequeño | Miles de características | Varias capas | No publicados como pesos | Solo papers |
| SAE de EleutherAI (varios) | SAE sobre Pythia | Variable | Varias capas | Apache 2.0 | Hugging Face |

La comparación directa es difícil porque cada SAE está atado a un modelo base distinto. La principal diferencia de este repositorio es que cubre un modelo MoE con capas en bucle, lo que exige el centrado por pase y permite estudiar dinámicas de representación ausentes en transformers estándar.

## Limitaciones y advertencias

- Vista previa temprana: los resultados son preliminares y el propio autor advierte de que no deben usarse como base firme en producción sin validación adicional.
- La capa 14 no supera el umbral de fidelidad del autor; la capa 21 queda en el límite (0,004 nats por encima, menos de un error estándar).
- El steering es débil en las capas 3, 17 y 21: solo entre el 1 % y el 5 % de las características muestreadas producen efecto.
- El centrado por pase es obligatorio; omitirlo invalida las activaciones y las direcciones de steering.
- La revisión del modelo base debe coincidir con la indicada en `config.json`; usar otra revisión puede romper la correspondencia de capas.
- Riesgo de interpretaciones erróneas: las características de un SAE no son necesariamente unidades semánticas causales; la fidelidad es una condición necesaria pero no suficiente.
- No se especifican idiomas soportados ni sesgos conocidos; se heredan del modelo base y de los datasets FineWeb-Edu y WildChat-1M.
- Licencia Apache 2.0 permite uso comercial del SAE, pero el uso del modelo base Inkling 2 Mini está sujeto a su propia licencia, que debe consultarse por separado.
- El repositorio no incluye pesos del modelo base ni cuantizaciones; solo los SAE y los índices de características.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mm1m1/inkling-2-mini-saes
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
- Paper de referencia sobre SAE TopK (arXiv:2410.13928): https://arxiv.org/abs/2410.13928
- Paper de referencia (arXiv:2611.13548): https://arxiv.org/abs/2611.13548
- Paper de referencia sobre interpretabilidad (arXiv:2408.05147): https://arxiv.org/abs/2408.05147
- Paper de referencia sobre SAE (arXiv:2406.04093): https://arxiv.org/abs/2406.04093
