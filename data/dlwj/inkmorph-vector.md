# dlwj/inkmorph-vector

## Resumen

InkMorph Vector es un modelo compacto de redes neuronales desarrollado por el usuario dlwj, orientado a la animación de trazos de tinta y la interpolación entre dibujos vectoriales. El sistema se compone de dos redes entrenadas desde cero: una de emparejamiento de trazos (5.025 parámetros) y otra de predicción de movimiento (89.924 parámetros), que en conjunto suman 94.949 parámetros. Resuelve el problema de transformar un conjunto de trazos en otro dibujo, generando trayectorias intermedias de movimiento, crecimiento y retracción.

Su relevancia radica en que ambos modelos se ejecutan íntegramente en el navegador, sin dependencias de red ni instalación de paquetes, con un archivo de pesos cuantizados en int8 de 338.013 bytes. Se entrenó en CPU y no utiliza ningún modelo de vídeo en tiempo de inferencia. El modelo está etiquetado para los idiomas inglés y chino, y se apoya en el conjunto de datos `dlwj/inkmorph-freehand-dataset-v3`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes MLP con activación ReLU: matcher (28 → 64 → 48 → 1) y motion (100 → 192 → 192 → 128 → 68) |
| Parametros totales | 94.949 (5.025 matcher + 89.924 motion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | int8 con escalas por salida y sesgos en coma flotante; SafeTensors en float32 |
| Idiomas soportados | en, zh |
| Licencia | no disponible |
| Formato de pesos | SafeTensors (float32), JavaScript (int8, 338.013 bytes) |

## Arquitectura y entrenamiento

La red de emparejamiento (matcher) es un perceptrón multicapa de 28 → 64 → 48 → 1 con ReLU que puntúa cada posible emparejamiento de trazos en ambas direcciones. Se entrenó con 460.800 problemas generados; aproximadamente la mitad de las trayectorias base provienen de 902 curvas utilizables trazadas a partir de los primeros fotogramas de 49 clips del InkMorph pilot, y el resto son procedurales. La red de movimiento (motion) es un MLP de 100 → 192 → 192 → 128 → 68 con ReLU, entrenada con 998.400 pares de trazos procedurales. Un solucionador geométrico genera las posiciones objetivo en cinco tiempos intermedios, equilibrando el desplazamiento de puntos y la rotación de segmentos adyacentes. La red predice dos correcciones 2D por punto en 17 muestras de longitud de arco, que se anulan en ambos extremos.

El ensamblado del dibujo combina los logits aprendidos con costes de desplazamiento y cobertura, resuelve una asignación global y adjunta los detalles restantes a las líneas móviles cercanas. El runtime conserva los nudos originales y mantiene conectadas las articulaciones persistentes. Ambas redes se entrenaron desde cero en CPU y no interviene ningún modelo de vídeo en la inferencia.

## Capacidades

- Animación de trazos de tinta entre dos dibujos vectoriales, con trayectorias de movimiento, crecimiento y retracción.
- Emparejamiento de trazos en ambas direcciones mediante la red matcher.
- Predicción de deformación de curvas emparejadas a lo largo del tiempo mediante la red motion.
- Interpolación lineal de puntos como alternativa (`"linear"` como tercer argumento de `plan`).
- Desactivación del emparejamiento aprendido (`learnedMatches: false`).
- Ejecución íntegra en navegador con JavaScript, sin instalación de paquetes ni conexión de red.
- Ejecución en Python con PyTorch y safetensors para predicciones individuales de cada red.
- Soporte de dibujos con puntos `[x, y, width]` y anchura opcional.
- Exportación de poses tras planificar una vez, con reproducción, inversión y scrubbing.
- Capacidades multilingües limitadas a las etiquetas en y zh; no es un modelo de lenguaje.

## Casos de uso

- Animación de logotipos y marcas: el modelo transforma los trazos de un logotipo en otro dibujo, generando poses intermedias que se pueden exportar tras planificar una sola vez, adecuado por su ejecución en navegador sin infraestructura.
- Educación interactiva de escritura: permite escribir una palabra en una almohadilla y dibujar su significado en la otra, con 92,67 % de acierto en la tarea de encontrar la curva deformada entre seis candidatos procedurales.
- Ilustración vectorial en el navegador: integrable en aplicaciones web mediante `vector/weights.js` y `vector/engine.js`, con un archivo de pesos de 338.013 bytes que no requiere servidor.
- Herramientas de accesibilidad para trazos: la interpolación entre dibujos permite generar transiciones suaves entre formas, con un error normalizado de 0,00338 frente al profesor de movimiento, muy inferior al 0,03114 de la interpolación lineal.
- Edición de bocetos importados: el sistema admite importar un sketch y emparejar sus trazos con otro dibujo, resolviendo la asignación global con costes de desplazamiento y cobertura.
- Aplicaciones offline: el estudio descargable `InkMorph.html` contiene dibujos, modelo y editor, por lo que funciona sin conexión de red ni instalación de paquetes.
- Prototipado de animación en Python: los helpers `inkmorph.py` y `curves.py` exponen las predicciones individuales de cada red para experimentación con PyTorch y safetensors.

## Benchmarks y rendimiento

| Tarea held-out | Resultado | Comparacion |
|---|---:|---:|
| Encontrar la curva deformada entre seis candidatos procedurales | 92,67 % | 82,25 % con el matcher anterior de siete pesos |
| Misma tarea con formas de escritura aumentadas | 90,77 % | 80,09 % con el matcher anterior |
| Error normalizado de puntos frente al profesor de movimiento | 0,00338 | 0,03114 con interpolación lineal |

Cada distribución utilizó 12.288 ensayos generados. La prueba de escritura a mano se basa en 179 curvas de 12 entradas no vistas. La prueba de movimiento mide la imitación del solucionador en nueve tiempos. Estas métricas no miden la preferencia del espectador. En 12 secuencias históricas de palabra a imagen, el sistema completo igualó la tinta intermedia más de cerca que la interpolación recta con las mismas asignaciones en 8 ejemplos; el emparejamiento por geometría con movimiento aprendido logró una distancia media ligeramente inferior al sistema completo.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo suma 94.949 parámetros y el archivo de navegador ocupa 338.013 bytes en int8, por lo que cabe en cualquier dispositivo con un navegador moderno.
- GPU recomendadas: no aplica; el entrenamiento se realizó en CPU y la inferencia se ejecuta en el navegador o en Python con PyTorch.
- Cabe en GPU consumer: sí, con un consumo de memoria despreciable; también en CPU y en dispositivos móviles con navegador.
- Opciones de despliegue: JavaScript en navegador (`vector/weights.js`, `vector/engine.js`, `vector/examples.js`, `vector/paint.js`), estudio offline `InkMorph.html`, y Python con PyTorch y safetensors (`inkmorph.py`, `curves.py`, `model.safetensors`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (animación de trazos vectoriales con redes neuronales en navegador).

## Limitaciones y advertencias

- La identidad de los trazos en dibujos no relacionados sigue siendo ambigua.
- Las métricas publicadas no miden la preferencia del espectador.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial.
- El emparejamiento por geometría con movimiento aprendido logró una distancia media ligeramente inferior al sistema completo en las secuencias históricas, lo que indica que el sistema completo no siempre es óptimo.
- La asignación completa, las articulaciones compartidas, la presión y los trazos extra solo están implementados en `engine.js`; los helpers de Python exponen únicamente predicciones individuales.
- El modelo no es un modelo de lenguaje y no tiene ventana de contexto ni capacidades de generación de texto, razonamiento o código.
- Riesgo de alucinación: no aplica en el sentido habitual; el riesgo se limita a emparejamientos incorrectos de trazos.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/dlwj/inkmorph-vector
- Space Draw in Vector Studio: https://huggingface.co/spaces/dlwj/inkmorph-vector-studio
- Space Stroke Lab: https://huggingface.co/spaces/dlwj/inkmorph-stroke-lab
- Estudio offline: https://huggingface.co/dlwj/inkmorph-vector/resolve/main/InkMorph.html?download=true
- Pesos del matcher: https://huggingface.co/dlwj/inkmorph-vector/resolve/main/components/matcher.safetensors?download=true
- Pesos de movimiento: https://huggingface.co/dlwj/inkmorph-vector/resolve/main/components/motion.safetensors?download=true
- Pesos combinados: https://huggingface.co/dlwj/inkmorph-vector/resolve/main/model.safetensors?download=true
- Pesos para navegador: https://huggingface.co/dlwj/inkmorph-vector/resolve/main/vector/weights.js?download=true
- Conjunto de datos: https://huggingface.co/datasets/dlwj/inkmorph-freehand-dataset-v3
- Imagen de ejemplo: https://huggingface.co/dlwj/inkmorph-vector/resolve/main/example.png
