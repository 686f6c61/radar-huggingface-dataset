# cheese-cakee/aniterm

## Resumen

aniterm es un sistema de renderizado neuronal de vídeo en tiempo real desarrollado por el usuario independiente cheese-cakee, publicado bajo licencia MIT. Su propósito no es generar texto ni razonar, sino convertir fotogramas de vídeo en secuencias de caracteres Unicode con color ANSI de 24 bits para su reproducción directa en terminales estándar, sin necesidad de protocolos gráficos como Kitty o Sixel. El modelo asociado, `GlyphNetV3`, es una red convolucional recurrente de tan solo 370.000 parámetros que selecciona, para cada celda de la rejilla de terminal, el glifo y color que mejor aproximan el fotograma original en el espacio de color Oklab.

El repositorio contiene dos conjuntos de pesos: `aniterm_v32.safetensors` (modelo principal, 370k parámetros, pensado para terminales con la fuente Cascadia Mono y un vocabulario de 739 glifos Unicode 16) y `aniterm_vq1024.safetensors` (variante opcional de 345k parámetros que emplea una fuente monoespaciada aprendida de 1.024 glifos en el área de uso privado Unicode, `AnitermVQ1024.ttf`). Ambos se distribuyen en formato safetensors con un tamaño inferior a 2 MiB.

La relevancia de este modelo es acotada pero específica: demuestra que es posible obtener calidad visual perceptual (LPIPS de 0,0923 en la variante vq1024 a 160×45) con un coste computacional mínimo, alcanzando 445 fps a 160×45 y 222 fps a 288×81 en una GPU de portátil RTX 4050. No es un modelo de lenguaje ni un modelo multimodal de propósito general; es un componente de renderizado especializado dentro de una herramienta de línea de comandos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GlyphNetV3: DWConvGRU + 2× U-Net + alineamiento de movimiento + reranker no lineal de shortlist, con solver WMMA FP16 de 3 términos en espacio Oklab |
| Parámetros totales | 370k (`aniterm_v32`); 345k (`aniterm_vq1024`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; procesa fotogramas de vídeo) |
| Tipos de cuantización | No disponible (pesos en FP16 según el solver descrito; no se documentan otras cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors; fuente TrueType (`AnitermVQ1024.ttf`) para la variante vq1024 |

## Arquitectura y entrenamiento

`GlyphNetV3` es una red neuronal convolucional-recurrente diseñada específicamente para la selección de glifos en terminal. El pipeline consta de un solver de álgebra lineal en Tensor Cores (WMMA FP16, esquema de tres términos de Ozaki) que evalúa los 739 glifos con alfa fraccional en el espacio Oklab y extrae una lista corta de 32 candidatos ordenados por warp para cada celda. A continuación, la red —compuesta por un `DWConvGRU`, dos bloques U-Net, alineamiento de movimiento y un reranker no lineal— puntúa esos 32 candidatos dentro de un kernel CUDA fusionado (`pick_oklab_rerank_kernel`) que se ejecuta mediante CUDA Graphs con doble buffer.

El entrenamiento se realizó en dos etapas. La primera empleó pérdidas perceptuales diferenciables con STE (straight-through estimator) multicelda: LPIPS, Oklab y bordes Sobel, orientadas a preservar el trazo nítido del line art. La segunda etapa aplicó RLOO GRPO sobre una retícula estratificada con un ancla KL congelada, con el objetivo de reducir los saltos discretos ("pops") y el parpadeo estático del fondo. Los datos de entrenamiento provienen exclusivamente de animación pública con licencia CC-BY: las particiones sin créditos de *Sol Levante* (Netflix / Production I.G.) y las películas abiertas de Blender, además de síntesis procedural de anime.

## Capacidades

- Renderizado de vídeo a texto Unicode con color ANSI de 24 bits en terminales estándar, sin protocolos gráficos externos.
- Selección por celda de glifo y color en espacio Oklab, con soporte de alfa fraccional y 739 glifos Unicode 16 (octantes y cuñas) en la variante principal.
- Vocabulario ampliado de 1.024 glifos en área de uso privado mediante la fuente aprendida `AnitermVQ1024.ttf` en la variante vq1024.
- Alineamiento de movimiento entre fotogramas para mantener coherencia temporal y reducir parpadeo.
- Reproducción en tiempo real con audio (`--audio`) y modo perceptual (`--perceptual`).
- Ejecución acelerada por CUDA con CUDA Graphs y kernels fusionados.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión semántica, tool calling ni capacidades de agente.

## Casos de uso

- Reproducción de vídeo en terminales remotos: el modelo permite visualizar animación dentro de una sesión SSH o un terminal sin soporte gráfico, convirtiendo cada fotograma en texto ANSI a 222–445 fps en una RTX 4050.
- Demostraciones y arte generativo en entornos de línea de comandos: útil para presentaciones, instalaciones artísticas o visualizaciones que deban ejecutarse en terminales estándar sin dependencias gráficas.
- Streaming de bajo ancho de banda: al representar cada fotograma como texto con color, el flujo resultante ocupa del orden de 174–184 KB por fotograma a 160×45, lo que puede interesar en canales de muy baja capacidad frente a vídeo comprimido convencional.
- Pruebas de pipelines de renderizado neuronal: el código y los pesos sirven como referencia reproducible para investigar selección discreta de glifos con STE y RL (GRPO), dado su reducido tamaño y su licencia permisiva.
- Integración en herramientas de monitorización o dashboards de terminal: la variante vq1024, con menor parpadeo estático (0,008 % a 160×45), es adecuada para paneles que se refrescan de forma continua.
- Investigación en percepción visual y métricas: los benchmarks publicados (LPIPS, SSIM, Edge F1, Oklab ΔE) sobre *Sol Levante* permiten comparar técnicas de cuantización perceptual en dominios discretos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre fotogramas no usados en entrenamiento de *Sol Levante* (CC BY 4.0), con renderizado de alfa fraccional y diff ANSI perceptual con `tolerance=2`.

A 160×45 (384 fotogramas):

| Modelo | Fuente / Vocabulario | LPIPS ↓ | Edge F1 ↑ | SSIM ↑ | Oklab ΔE ↓ | Pop % ↓ | Static Flk % ↓ | KB / fotograma ↓ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| v2 | Stock 414α | 0,1957 | 0,7003 | 0,8609 | 0,01651 | 1,372 | 0,022 | 174,28 |
| v3.1 | Stock 739α | 0,1865 | 0,7105 | 0,8658 | 0,01623 | 1,926 | 0,057 | 178,80 |
| v3.2 (solo etapa 1) | Stock 739α | 0,1815 | 0,7126 | 0,8651 | 0,01632 | 1,940 | 0,068 | 177,75 |
| v3.2 (completo, + RL) | Stock 739α | 0,1835 | 0,7115 | 0,8655 | 0,01628 | 1,859 | 0,036 | 177,54 |
| vq1024 | AnitermVQ1024.ttf | 0,0923 | 0,7596 | 0,9115 | 0,01286 | 1,679 | 0,008 | 184,22 |

A 288×81 (6 pt, 120 fotogramas):

| Modelo | Fuente / Vocabulario | LPIPS ↓ | Edge F1 ↑ | SSIM ↑ | Oklab ΔE ↓ | Pop % ↓ | Static Flk % ↓ |
|---|---|---:|---:|---:|---:|---:|---:|
| v2 | Stock 414α | 0,1436 | 0,7230 | 0,9083 | 0,01181 | 0,915 | 0,002 |
| v3.1 | Stock 739α | 0,1392 | 0,7323 | 0,9110 | 0,01159 | 1,150 | 0,001 |
| v3.2 (completo) | Stock 739α | 0,1379 | 0,7315 | 0,9105 | 0,01163 | 1,142 | 0,001 |
| vq1024 | AnitermVQ1024.ttf | 0,0854 | 0,7898 | 0,9278 | 0,01127 | 1,071 | 0,003 |

Rendimiento en RTX 4050 (portátil): 2,24 ms por fotograma (445 fps) a 160×45; 4,50 ms (222 fps) a 288×81; 18,64 ms (53,6 fps) a 580×163.

## Requisitos de hardware

- GPU NVIDIA con soporte de Tensor Cores y CUDA; el solver WMMA FP16 es requisito de la ruta rápida.
- Referencia del autor: RTX 4050 de portátil alcanza 445 fps a 160×45 y 222 fps a 288×81.
- VRAM estimada: no disponible de forma explícita; los pesos ocupan menos de 2 MiB, por lo que el consumo vendrá dominado por buffers de vídeo y kernels, no por el modelo.
- Cabe en cualquier GPU consumer NVIDIA moderna con CUDA; no se documenta soporte para CPU, AMD o Apple Silicon.
- Despliegue mediante la herramienta `aniterm` (clonado del repositorio, `pip install -e .`, `make all`), con verificación previa mediante `aniterm doctor` y descarga automática de pesos con verificación SHA-256.
- Fuente recomendada: Cascadia Mono (incluida en Windows Terminal 1.25+) para la variante principal; `AnitermVQ1024.ttf` para la variante vq1024.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de renderizado neuronal a terminal en la documentación proporcionada. La comparativa interna del autor se limita a versiones previas del propio sistema:

| Versión | Parámetros | Vocabulario | LPIPS ↓ (160×45) | Licencia |
|---|---:|---:|---:|---|
| v2 | No disponible | 414α | 0,1957 | MIT |
| v3.1 | No disponible | 739α | 0,1865 | MIT |
| v3.2 | 370k | 739α | 0,1835 | MIT |
| vq1024 | 345k | 1.024 glifos PUA | 0,0923 | MIT |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni multimodal: no genera texto, no razona, no responde preguntas y no procesa instrucciones.
- Dependencia fuerte de la GPU y de CUDA; sin Tensor Cores no se garantiza el rendimiento publicado.
- La calidad visual depende de la fuente instalada: sin Cascadia Mono o sin `AnitermVQ1024.ttf` según la variante, los glifos pueden no renderizarse correctamente.
- La variante vq1024 requiere instalar una fuente de área de uso privado, lo que puede no ser compatible con todos los terminales o entornos.
- Entrenado exclusivamente con animación CC-BY (*Sol Levante* y películas de Blender) y síntesis procedural; su comportamiento en otros dominios visuales (imagen real, texto en pantalla, escenas oscuras) no está documentado.
- Riesgo de artefactos temporales: el propio autor reporta tasas de "pop" del 1,1–1,9 % y parpadeo estático de hasta 0,068 % según variante y resolución.
- El repositorio tiene un tamaño de 0,0 GB y 37 descargas en el momento de la consulta, lo que indica una adopción muy limitada y escasa validación externa.
- Licencia MIT para código y pesos, pero los medios de demostración y benchmarks usan *Sol Levante* bajo CC BY 4.0, con obligación de atribución a Netflix / Production I.G.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cheese-cakee/aniterm
- Repositorio del proyecto: https://github.com/cheese-cakee/aniterm
- *Sol Levante* (Netflix Open Content): https://opencontent.netflix.com/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
