# cheese-cakee/aniterm

## Resumen

aniterm es un sistema de renderizado neuronal que convierte video en secuencias de texto UTF-8 con colores ANSI de 24 bits, permitiendo reproducir animacion en una terminal a mas de 222 fps. Lo desarrolla el autor independiente cheese-cakee y se distribuye con licencia MIT. No es un modelo de lenguaje: es un modelo de video-to-video de muy pequeno tamano (370k parametros en su variante principal) que aprende a mapear fotogramas de video a una rejilla de glifos y colores de terminal.

El problema que resuelve es la reproduccion de video de alta fidelidad en entornos sin capacidades graficas, usando unicamente caracteres y secuencias de escape ANSI. El repositorio incluye dos conjuntos de pesos: `aniterm_v32.safetensors` (370k parametros, pensado para la fuente estandar Cascadia Mono con 739 glifos) y `aniterm_vq1024.safetensors` (345k parametros, para una fuente monospace PUA aprendida de 1.024 glifos). Tambien se distribuye la fuente `AnitermVQ1024.ttf`.

La relevancia actual reside en su enfoque de entrenamiento en dos etapas (STE en etapa 1 y RL con GRPO en etapa 2) aplicado a un dominio muy especifico, con metricas perceptuales (LPIPS, SSIM, Edge F1, ΔE) sobre el corto *Sol Levante*. Es un ejemplo de modelo diminuto y especializado, no de un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de renderizado (glyphnet-v3), no disponible el detalle interno |
| Parametros totales | 370k (`aniterm_v32`); 345k (`aniterm_vq1024`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de video-to-video, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura se identifica en los tags como `aniterm-glyphnet-v3`. El entrenamiento consta de dos etapas: una primera con Straight-Through Estimator (STE) y una segunda con aprendizaje por refuerzo mediante GRPO. El modelo aprende a seleccionar glifos y colores ANSI de 24 bits para aproximar cada fotograma, con renderizado de alfa fraccional y una tolerancia perceptual de 2 en la diferencia ANSI.

Los datos de entrenamiento son exclusivamente material publico con licencia CC-BY: el corto *Sol Levante* de Netflix y peliculas abiertas de Blender, ademas de sintesis procedural. No se especifica el numero de tokens ni el volumen de fotogramas de entrenamiento. La variante `vq1024` incorpora una fuente monospace PUA aprendida de 1.024 glifos (`U+E000..U+E3FF`) que mejora sustancialmente las metricas perceptuales.

## Capacidades

- Conversion de video a texto UTF-8 con colores ANSI de 24 bits.
- Renderizado a mas de 222 fps segun el autor.
- Soporte de audio (`--audio`) y modo perceptual (`--perceptual`).
- Dos modos de fuente: fuente estandar Cascadia Mono (739 glifos) y fuente PUA aprendida (1.024 glifos).
- Salida de video-to-video orientada a terminal, sin capacidad de generacion de texto, razonamiento ni codigo.
- No dispone de tool calling, agentes, capacidades multilingues ni modo thinking.

## Casos de uso

- Reproduccion de video en terminales remotas: util para visualizar animacion en sesiones SSH sin entorno grafico, aprovechando la salida UTF-8 y ANSI.
- Demos artisticas y visualizaciones en vivo: el renderizado a 222+ fps permite animaciones fluidas en presentaciones o streams de terminal.
- Monitorizacion ligera en servidores: puede mostrar contenido visual en logs o paneles de terminal sin dependencias graficas.
- Prototipado de interfaces TUI: sirve como referencia para integrar renderizado de video en aplicaciones de terminal.
- Investigacion en renderizado neuronal: caso de estudio de STE + GRPO aplicado a un dominio restringido.
- Contenido educativo sobre ANSI y glifos: permite ilustrar el mapeo entre pixeles y caracteres en entornos docentes.

## Benchmarks y rendimiento

Resultados sobre *Sol Levante* (CC BY 4.0), fotogramas no acreditados, tolerancia perceptual 2:

**160x45 (384 fotogramas)**

| Modelo | Fuente | LPIPS ↓ | Edge F1 ↑ | SSIM ↑ | ΔE ↓ | Pop % ↓ | Static Flk % ↓ | KB/f ↓ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| v2 | Stock 414α | 0.1958 | 0.7003 | 0.8609 | 0.01651 | 1.374 | 0.022 | 178.63 |
| v3.1 | Stock 739α | 0.1865 | 0.7105 | 0.8658 | 0.01623 | 1.926 | 0.057 | 183.25 |
| v3.2 (Stage-1 only) | Stock 739α | 0.1815 | 0.7126 | 0.8651 | 0.01632 | 1.940 | 0.068 | 182.17 |
| v3.2 (default) | Stock 739α | 0.1835 | 0.7115 | 0.8655 | 0.01628 | 1.859 | 0.036 | 181.96 |
| vq1024 | AnitermVQ1024.ttf | 0.0932 | 0.7615 | 0.9089 | 0.01329 | 1.740 | 0.037 | 188.65 |

**288x81 (6 pt, 120 fotogramas)**

| Modelo | Fuente | LPIPS ↓ | Edge F1 ↑ | SSIM ↑ | ΔE ↓ | Pop % ↓ | Static Flk % ↓ |
|---|---|---:|---:|---:|---:|---:|---:|
| v2 | Stock 414α | 0.1436 | 0.7230 | 0.9083 | 0.01181 | 0.915 | 0.002 |
| v3.1 | Stock 739α | 0.1393 | 0.7323 | 0.9110 | 0.01159 | 1.151 | 0.001 |
| v3.2 (Stage-1 only) | Stock 739α | 0.1368 | 0.7320 | 0.9102 | 0.01167 | 1.157 | 0.000 |
| v3.2 (default) | Stock 739α | 0.1379 | 0.7315 | 0.9105 | 0.01163 | 1.142 | 0.001 |
| vq1024 | AnitermVQ1024.ttf | 0.0690 | 0.8152 | 0.9428 | 0.00952 | 1.392 | 0.001 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, dado el tamano de pesos (1,72 MiB y 1,73 MiB); no disponible cifra exacta.
- GPU recomendadas: cualquier GPU con CUDA compatible; no se especifican modelos concretos.
- Cabe en GPU de consumo: si, con margen amplio por el tamano del modelo.
- Opciones de despliegue: repositorio oficial `aniterm` (compilacion con `make all` y CUDA), descarga de pesos via `hf`.
- Latencia y throughput: el autor indica 222+ fps; no se detallan latencias por hardware.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (renderizado neuronal video-a-terminal).

## Limitaciones y advertencias

- Entrenado solo con *Sol Levante* y peliculas abiertas de Blender mas sintesis procedural; puede generalizar mal a otros dominios visuales.
- No es un modelo de lenguaje: no genera texto, razonamiento ni codigo.
- Las metricas se limitan a un unico corto de referencia; no hay evaluacion en otros datasets.
- El modo con fuente PUA requiere instalar `AnitermVQ1024.ttf`; sin ella no se obtienen las metricas de la variante `vq1024`.
- Riesgo de artefactos perceptuales (pop y flicker estatico) documentados en las tablas.
- Licencia MIT permite uso comercial, pero el material de entrenamiento es CC-BY y conviene verificar atribuciones.
- Repositorio con 62 descargas y 0 likes: ecosistema muy pequeno y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/cheese-cakee/aniterm
- Repositorio GitHub: https://github.com/cheese-cakee/aniterm
- Fuente de video *Sol Levante*: https://opencontent.netflix.com/
- Blender Open Movies: no disponible URL concreta en la informacion proporcionada.
