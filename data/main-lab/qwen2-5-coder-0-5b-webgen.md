# MAIN-Lab/qwen2.5-coder-0.5b-webgen

## Resumen

Qwen2.5-Coder-0.5B-webgen es un adaptador LoRA publicado por MAIN-Lab sobre el modelo base Qwen/Qwen2.5-Coder-0.5B-Instruct. Su proposito es convertir una descripcion breve en lenguaje natural (por ejemplo, "web para una floristeria, clara y colorida") en un fichero `index.html` completo y autocontenido, con HTML, CSS y JavaScript en un unico documento. El modelo base es un transformer decoder-only de 0,5 mil millones de parametros desarrollado por Alibaba Qwen, especializado en generacion de codigo.

El adaptador se entrena con MLX-LM (rango 16, 3 epocas, unos 9 minutos en un Apple M5) sobre 88 paginas de ejemplo escritas y revisadas de forma cruzada por Claude Code y ChatGPT Codex. Segun la model card, el autor afirma que ambos asistentes colaboraron en el entrenamiento, un detalle que conviene tratar con cautela porque no se documenta el procedimiento exacto.

Es relevante ahora como ejemplo de microespecializacion: un LoRA pequeno sobre un modelo de 0,5B que mejora de forma medible la generacion de paginas web completas en prompts no vistos, con un coste de entrenamiento minimo y despliegue posible en hardware Apple Silicon. No obstante, los resultados son preliminares (10 prompts de prueba) y el propio autor reconoce fallos frecuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre el modelo base |
| Parametros totales | 0,5B (modelo base Qwen2.5-Coder-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base; el autor usa `--max-tokens 6144` en generacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en formato MLX; el modelo base admite cuantizacion, pero no se detalla) |
| Idiomas soportados | no disponible (prompts de ejemplo en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | adaptador LoRA para MLX-LM (libreria `mlx`); el modelo base en safetensors/MLX |
| Rango LoRA | 16 |
| Epocas de entrenamiento | 3 |
| Tamano del repositorio | 0,0 GB (adaptador de pesos ligeros) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de Qwen2.5-Coder en su variante Instruct de 0,5B, orientado a generacion de codigo. Sobre el se aplica un adaptador LoRA de rango 16 entrenado con MLX-LM durante 3 epocas sobre un conjunto de 88 paginas de ejemplo. Cada ejemplo es una pagina web completa, escrita y revisada de forma cruzada por Claude Code y ChatGPT Codex segun la model card, lo que sugiere un pipeline de generacion y curacion asistida por LLM.

No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. La innovacion principal no es arquitectonica sino de especializacion: un adaptador muy pequeno que empuja al modelo base a producir un `index.html` autocontenido (HTML, CSS y JS en un solo fichero) en lugar de fragmentos de codigo sueltos. El coste de entrenamiento es minimo (9 minutos en un Apple M5).

## Capacidades

- Generacion de paginas web completas y autocontenidas en un unico `index.html` a partir de una frase descriptiva.
- Produccion de HTML, CSS y JavaScript embebidos, incluidos elementos graficos como SVG.
- Diseno responsive: en la prueba del autor, las primeras 4 paginas generadas funcionaron en movil.
- Generacion de codigo general heredada del modelo base Qwen2.5-Coder-0.5B-Instruct.
- Instrucciones en lenguaje natural para describir estilo, tematica y tono de la pagina.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas (los ejemplos de la model card estan en ingles).
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Prototipado rapido de landing pages: a partir de una frase como "web para una floristeria, clara y colorida", el modelo genera un `index.html` que sirve como primer borrador para iterar manualmente o con otro modelo.
- Generacion de maquetas para validacion de ideas: equipos de producto pueden pedir varias variantes de una pagina en minutos y evaluar la direccion visual antes de invertir en diseno.
- Educacion y demostraciones: util para mostrar en clase o talleres como un LoRA pequeno especializa un modelo de 0,5B en una tarea concreta con coste minimo.
- Despliegue local en Apple Silicon: al usar MLX, puede ejecutarse en un Mac sin GPU dedicada para generar paginas de prueba offline.
- Generacion de paginas estaticas simples para blogs o portfolios personales, donde un unico fichero HTML es suficiente y no se requiere backend.
- Base para experimentos de microespecializacion: sirve como plantilla para entrenar adaptadores similares sobre otros dominios (formularios, dashboards, correos HTML) con pocos ejemplos y MLX-LM.
- Generacion de snippets de maquetacion para integrar en pipelines de contenido, siempre con revision humana dado el riesgo de salidas incompletas.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de la model card, medidos sobre 10 prompts no vistos en entrenamiento. No se ofrecen comparaciones con otros modelos.

| Metrica | Antes (modelo base) | Despues (con LoRA) |
|---|---|---|
| Supera las 5 comprobaciones (10 prompts) | 0/10 | 4/10 |
| Renderiza correctamente (primeros 4 prompts) | 0/4 | 4/4 |
| Funciona en movil (primeros 4) | 0/4 | 4/4 |
| Fichero valido (primeros 4) | 4/4 | 2/4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, al tratarse de un modelo de 0,5B con adaptador LoRA; cabe holgadamente en cualquier GPU consumer moderna e incluso en memoria unificada de Apple Silicon.
- GPU recomendadas: cualquier Apple Silicon (el autor entreno en un M5 y usa MLX); en el ecosistema CUDA, una RTX 3060 o superior es mas que suficiente para el modelo base.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas de VRAM; en Apple Silicon se ejecuta via MLX.
- Opciones de despliegue: MLX-LM (`mlx_lm.generate`) es el soportado oficialmente por el autor. El modelo base Qwen2.5-Coder-0.5B-Instruct tambien puede servirse con llama.cpp, Ollama o vLLM, aunque el adaptador LoRA esta empaquetado para MLX y requeriria conversion para otros runtimes.
- Latencia y throughput estimados: no disponibles; el autor solo reporta el tiempo de entrenamiento (9 minutos en un M5).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-0.5B-webgen (este) | 0,5B + LoRA r16 | no disponible | Generacion de paginas web | Apache 2.0 | Hugging Face (MLX) |
| Qwen2.5-Coder-0.5B-Instruct (base) | 0,5B | no disponible | Codigo general | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible | Codigo general | Apache 2.0 | Hugging Face |
| Modelos de generacion web de mayor tamano (p. ej. variantes de 7B o superiores) | 7B+ | no disponible | Codigo y web | variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Prueba muy pequena: solo 10 prompts de evaluacion, insuficiente para conclusiones robustas.
- Salidas incompletas: en algunos prompts el modelo repite una forma SVG hasta agotar los tokens y la pagina queda sin terminar.
- Ignora instrucciones de estilo: a menudo no respeta los colores solicitados y copia en exceso patrones de sus ejemplos de entrenamiento.
- Regresion en validez de fichero: en la prueba, la tasa de fichero valido bajo de 4/4 a 2/4 en los primeros 4 prompts, aunque mejoraron el renderizado y la adaptacion a movil.
- Riesgo de alucinacion en contenido textual y en enlaces o recursos referenciados dentro del HTML.
- Idiomas y sesgos: no se documentan; los ejemplos estan en ingles, por lo que el comportamiento en castellano no esta verificado.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones del modelo base Qwen2.5-Coder-0.5B-Instruct; conviene revisar la licencia y condiciones del modelo base.
- En produccion: requiere revision humana obligatoria, especialmente por salidas truncadas o paginas incompletas.
- Dependencia de MLX: el adaptador esta empaquetado para MLX-LM; su uso en otros runtimes no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MAIN-Lab/qwen2.5-coder-0.5b-webgen
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Sitio del autor: https://main-lab.pages.dev
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
